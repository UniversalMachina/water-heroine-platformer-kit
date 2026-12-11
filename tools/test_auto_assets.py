"""Stdlib tests with fake workers/clocks; never invokes real Codex or image tools."""
import contextlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
import auto_assets as app

class FakeClock:
    def __init__(self, now=1800000000, interrupt=False):
        self.value=now; self.sleeps=[]; self.interrupt=interrupt
    def now(self): return self.value
    def sleep(self, seconds):
        self.sleeps.append(seconds)
        self.value+=seconds
        if self.interrupt:
            self.interrupt=False
            raise KeyboardInterrupt()

class FakeWorker:
    def __init__(self, *steps): self.steps=list(steps); self.calls=[]
    def run(self,args,prompt,root,log,on_event):
        self.calls.append(list(args)); step=self.steps.pop(0)
        for event in step.get('events',[]): on_event(event)
        if step.get('interrupt'): raise KeyboardInterrupt()
        if step.get('change'):
            (root/'STATUS.md').write_text(step['change'])
        if 'result' in step:
            Path(args[args.index('-o')+1]).write_text(json.dumps(step['result']))
        return step.get('exit',0)

def result(status, summary='test', retry_at=None):
    return {'status':status,'summary':summary,'retry_at':retry_at}
def started(thread='local-thread-123'):
    return {'type':'thread.started','thread_id':thread}
def cap(**extra):
    return {'type':'turn.failed','error':{'code':'usage_limit_reached','message':'You have hit your usage limit',**extra}}

class RunnerTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)
        (self.root/'docs').mkdir();(self.root/'tools').mkdir()
        for name in ['AGENTS.md','STATUS.md','docs/PRODUCTION_GATES.md','tools/batch-result.schema.json']:
            (self.root/name).write_text('checkpoint')
        self.quiet=contextlib.redirect_stdout(io.StringIO());self.quiet.__enter__()
    def tearDown(self):
        self.quiet.__exit__(None,None,None);self.temp.cleanup()
    def engine(self,worker,clock=None,**limits):
        return app.Engine(self.root,['fake-codex'],worker=worker,clock=clock or FakeClock(),**limits)
    def test_cap_waits_and_resumes_exact_thread(self):
        worker=FakeWorker({'events':[started(),cap()],'exit':1},{'events':[started()],'result':result('all_done')})
        clock=FakeClock();engine=self.engine(worker,clock)
        self.assertEqual(engine.run(),0);self.assertEqual(sum(clock.sleeps),1800)
        self.assertIn('resume',worker.calls[1]);self.assertEqual(worker.calls[1][worker.calls[1].index('resume')+1],'local-thread-123')
        self.assertEqual(engine.state['wait_spent_seconds'],1800)
    def test_early_cap_without_thread_uses_checkpoint_fresh(self):
        worker=FakeWorker({'events':[cap()],'exit':1},{'result':result('all_done')})
        self.assertEqual(self.engine(worker).run(),0);self.assertNotIn('resume',worker.calls[1])
    def test_explicit_reset_honored(self):
        clock=FakeClock();target=clock.now()+90
        worker=FakeWorker({'events':[started(),cap(reset_at=target)],'exit':1},{'result':result('all_done')})
        self.assertEqual(self.engine(worker,clock).run(),0);self.assertEqual(sum(clock.sleeps),90)
    def test_structured_image_cap_recovers(self):
        worker=FakeWorker({'events':[started()],'result':result('usage_limited','Image service explicitly reported rate limit')},{'result':result('all_done')})
        self.assertEqual(self.engine(worker).run(),0);self.assertIn('resume',worker.calls[1])
    def test_item_text_never_classified_as_cap(self):
        worker=FakeWorker({'events':[{'type':'item.completed','item':{'text':'You have hit your usage limit'}}],'exit':1})
        clock=FakeClock();self.assertEqual(self.engine(worker,clock).run(),2);self.assertEqual(clock.sleeps,[])
    def test_auth_network_unknown_are_terminal(self):
        for message in ['Authentication failed; rate limit exceeded','Network connection timeout','Unknown worker error']:
            with self.subTest(message=message):
                state=self.root/'.local/auto-assets-state.json';state.unlink(missing_ok=True)
                worker=FakeWorker({'events':[{'type':'error','message':message}],'exit':1});clock=FakeClock()
                self.assertEqual(self.engine(worker,clock).run(),2);self.assertEqual(clock.sleeps,[])
    def test_mixed_structured_error_stops(self):
        worker=FakeWorker({'result':result('usage_limited','Authentication failed; usage limit exceeded')})
        clock=FakeClock();self.assertEqual(self.engine(worker,clock).run(),2);self.assertFalse(clock.sleeps)
    def test_explicit_blocker_overrides_cli_cap(self):
        worker=FakeWorker({'events':[cap()],'result':result('blocked','Required image tool missing')})
        clock=FakeClock();self.assertEqual(self.engine(worker,clock).run(),2);self.assertFalse(clock.sleeps)
    def test_relaunch_recovers_durable_wait(self):
        clock=FakeClock(interrupt=True);worker=FakeWorker({'events':[started(),cap()],'exit':1})
        engine=self.engine(worker,clock);self.assertEqual(engine.run(),130)
        saved=json.loads(engine.path.read_text());self.assertEqual(saved['phase'],'waiting');self.assertEqual(saved['thread_id'],'local-thread-123')
        resumed=FakeWorker({'result':result('all_done')});self.assertEqual(self.engine(resumed,clock).run(),0)
        self.assertIn('resume',resumed.calls[0]);self.assertEqual(sum(clock.sleeps),1800)
    def test_relaunch_running_thread_after_interrupt(self):
        worker=FakeWorker({'events':[started()],'interrupt':True});engine=self.engine(worker)
        self.assertEqual(engine.run(),130)
        resumed=FakeWorker({'result':result('all_done')});self.assertEqual(self.engine(resumed).run(),0);self.assertIn('resume',resumed.calls[0])
    def test_cumulative_wait_budget_stops(self):
        worker=FakeWorker({'events':[cap()],'exit':1});clock=FakeClock();engine=self.engine(worker,clock,max_wait=75)
        self.assertEqual(engine.run(),2);self.assertEqual(sum(clock.sleeps),75);self.assertEqual(len(worker.calls),1)
    def test_finite_successful_batches_and_fresh_threads(self):
        worker=FakeWorker({'events':[started('one')],'change':'one','result':result('completed_batch')},{'events':[started('two')],'change':'two','result':result('completed_batch')})
        engine=self.engine(worker,max_batches=2);self.assertEqual(engine.run(),2);self.assertEqual(engine.state['successful_batches'],2)
        self.assertTrue(all('resume' not in call for call in worker.calls))
    def test_no_progress_stops_completed_batch(self):
        engine=self.engine(FakeWorker({'result':result('completed_batch')}));self.assertEqual(engine.run(),2);self.assertIn('No saved workspace progress',engine.state['last_summary'])
    def test_missing_required_tool_blocked_status_stops(self):
        engine=self.engine(FakeWorker({'result':result('blocked','Required image-editing tool is missing')}));self.assertEqual(engine.run(),2)
    def test_stale_result_cannot_mark_done(self):
        worker=FakeWorker({});engine=self.engine(worker);(engine.local/'batch-00001.result.json').write_text(json.dumps(result('all_done')))
        self.assertEqual(engine.run(),2);self.assertEqual(engine.state['phase'],'blocked')
    def test_bad_schema_stops_without_retry(self):
        worker=FakeWorker({'result':{'status':['usage_limited'],'summary':'bad','retry_at':None}})
        self.assertEqual(self.engine(worker).run(),2)
    def test_malformed_state_stops_clearly(self):
        engine=self.engine(FakeWorker());engine.state['wait_spent_seconds']='not-a-number';engine.save()
        with self.assertRaises(app.Stop): self.engine(FakeWorker())
    def test_non_object_state_stops_clearly(self):
        engine=self.engine(FakeWorker());engine.path.write_text('[]')
        with self.assertRaises(app.Stop): self.engine(FakeWorker())
    def test_wrong_resume_thread_stops(self):
        worker=FakeWorker({'events':[started('one'),cap()],'exit':1},{'events':[started('two')],'result':result('all_done')})
        self.assertEqual(self.engine(worker).run(),2)
    def test_unknown_error_overrides_usage_limit(self):
        worker=FakeWorker({'events':[cap(),{'type':'error','message':'Broken output file'}],'exit':1});clock=FakeClock()
        self.assertEqual(self.engine(worker,clock).run(),2);self.assertFalse(clock.sleeps)
    def test_existing_done_never_launches(self):
        engine=self.engine(FakeWorker({'result':result('all_done')}));self.assertEqual(engine.run(),0)
        self.assertEqual(self.engine(FakeWorker()).run(),0)
    def test_exclusive_lock_releases(self):
        path=self.root/'.local/batch.lock'
        with app.ExclusiveLock(path):
            with self.assertRaises(app.Stop):
                with app.ExclusiveLock(path): pass
        with app.ExclusiveLock(path): pass
    def test_logs_and_cache_do_not_fake_progress(self):
        before=app.fingerprint(self.root);(self.root/'.local').mkdir();(self.root/'.local/fake.log').write_text('new output');(self.root/'.godot').mkdir();(self.root/'.godot/cache').write_text('cache')
        self.assertEqual(before,app.fingerprint(self.root))

class ParserAndLaunchTests(unittest.TestCase):
    def test_reset_parsing_is_unambiguous(self):
        self.assertEqual(app.reset_timestamp('2027-01-01T00:00:00Z'),1798761600)
        self.assertEqual(app.reset_timestamp(1798761600000),1798761600)
        for value in ['2027-01-01T00:00:00','11am','tomorrow',None,float('nan')]: self.assertIsNone(app.reset_timestamp(value))
    def test_known_limit_messages_only(self):
        self.assertTrue(app.cap_diagnostic({'message':'You have hit your usage limit'})[0])
        self.assertTrue(app.cap_diagnostic({'message':"You've hit your usage limit"})[0])
        self.assertFalse(app.cap_diagnostic({'message':'I wonder whether there is a limit'})[0])
    def test_negated_cap_messages_stop(self):
        for message in ['Not rate-limited; unsupported model error','Usage limit has not been exceeded','No rate limit; unsupported model error']:
            with self.subTest(message=message):
                self.assertEqual(app.cap_diagnostic({'message':message}),(False,None))
    def test_explicit_unknown_codes_override_cap_words(self):
        for code in ['401','403','unsupported_model','unknown_error']:
            with self.subTest(code=code):
                self.assertEqual(app.cap_diagnostic({'code':code,'message':'Usage limit exceeded; HTTP 401'}),(False,None))
                self.assertEqual(app.cap_diagnostic({'code':code,'message':'Usage limit exceeded'}),(False,None))
    def test_http_auth_status_overrides_known_cap_code(self):
        for key in ['status','status_code','http_status','http_status_code']:
            for value in [401,'401',403,'403']:
                with self.subTest(key=key,value=value):
                    self.assertEqual(app.cap_diagnostic({'code':'usage_limit_reached','message':'Usage limit exceeded',key:value}),(False,None))
        self.assertEqual(app.cap_diagnostic({'message':'Usage limit exceeded; HTTP 403'}),(False,None))
    def test_api_environment_rejected_without_execution(self):
        runner=mock.Mock()
        with self.assertRaises(app.Stop): app.subscription_preflight(['fake'],runner,{'OPENAI_API_KEY':'secret-never-print'})
        runner.assert_not_called()
    def test_only_chatgpt_login_accepted(self):
        runner=mock.Mock(return_value=subprocess.CompletedProcess([],0,'','Logged in using ChatGPT\n'))
        app.subscription_preflight(['fake'],runner,{})
        for text in ['Logged in using API key','unknown future login format']:
            runner.return_value=subprocess.CompletedProcess([],0,text,'')
            with self.assertRaises(app.Stop): app.subscription_preflight(['fake'],runner,{})
    def test_dry_run_does_not_resolve_or_execute_codex(self):
        with mock.patch.object(app,'resolve_codex',side_effect=AssertionError('must not run')),contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(app.main(['--dry-run']),0)
    def test_nonfinite_wait_limit_rejected(self):
        for value in ['nan','inf']:
            with self.subTest(value=value),contextlib.redirect_stderr(io.StringIO()),self.assertRaises(SystemExit): app.main(['--max-wait-hours',value,'--dry-run'])
    def test_resume_command_keeps_sandbox_and_stdin_prompt(self):
        args=app.command(['codex'],'schema','result','local-thread')
        self.assertEqual(args[:6],['codex','exec','--sandbox','workspace-write','resume','local-thread']);self.assertEqual(args[-1],'-')
    @unittest.skipUnless(shutil.which('node'),'Node is needed only for this fake npm shim compatibility test')
    def test_fake_cmd_npm_shim_without_shell_or_real_codex(self):
        with tempfile.TemporaryDirectory(prefix='fake shim & ') as temporary:
            root=Path(temporary);shim=root/'codex.cmd';shim.write_text('@echo NEVER RUN THIS SHIM\n@rem node_modules\\@openai\\codex\\bin\\codex.js\nexit /b 77\n')
            # POSIX shutil.which requires the executable bit even for this fake
            # Windows shim; resolve_codex still invokes its Node target directly.
            shim.chmod(0o700)
            script=root/'node_modules/@openai/codex/bin/codex.js';script.parent.mkdir(parents=True)
            script.write_text("const fs=require('fs');let text='';process.stdin.on('data',v=>text+=v);process.stdin.on('end',()=>{fs.writeFileSync('seen.json',JSON.stringify({args:process.argv.slice(2),text}));console.log(JSON.stringify({type:'thread.started',thread_id:'fake-only'}));});")
            executable=app.resolve_codex(str(shim));events=[];prompt='Literal quotes " & %PATH% | > must stay stdin'
            self.assertEqual(app.Worker().run(executable+['exec','-'],prompt,root,root/'worker.log',events.append),0)
            self.assertEqual(json.loads((root/'seen.json').read_text())['text'],prompt);self.assertEqual(events[0]['thread_id'],'fake-only')
    @unittest.skipUnless(os.name=='nt','Windows cancellation fallback')
    def test_taskkill_timeout_still_kills_direct_child(self):
        child=mock.Mock();child.pid=987654;child.poll.return_value=None
        with mock.patch.object(app.subprocess,'run',side_effect=subprocess.TimeoutExpired('taskkill',15)),contextlib.redirect_stderr(io.StringIO()): app.stop_child(child)
        child.kill.assert_called_once();child.wait.assert_called()

if __name__=='__main__': unittest.main()
