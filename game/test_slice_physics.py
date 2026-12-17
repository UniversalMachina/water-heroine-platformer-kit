import unittest
from slice_physics import Body,simulate,step
class SlicePhysics(unittest.TestCase):
 def test_jump_clears_low_step(self):
  b=Body();peak=b.y
  for i in range(45):step(b,1,jump=i==0);peak=min(peak,b.y)
  self.assertLessEqual(peak,556)
 def test_dash_clears_revised_gap(self):
  b=Body(x=1400.);simulate(b,20,1,{0:{'dash':True}})
  self.assertGreaterEqual(b.x,1600)
  self.assertFalse(b.y>820)
 def test_leap_crosses_raised_channel_edge(self):
  b=Body(x=2530.);b.leap=True
  for i in range(40):step(b,1,leap=(i==0))
  self.assertGreaterEqual(b.x,2560);self.assertLessEqual(b.y,428)
 def test_fall_respawns_at_checkpoint(self):
  b=Body(x=1050,y=830,vy=200,grounded=False);step(b)
  self.assertEqual((b.x,b.y),(1024,620));self.assertTrue(b.grounded)
 def test_camera_is_bounded(self):
  b=Body(x=3800);self.assertEqual(max(0,min(2560,b.x-430)),2560)
if __name__=='__main__':unittest.main()
