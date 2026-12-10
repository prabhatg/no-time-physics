import unittest
from score_roots import score

F={
 "candidate_primary_f7_minus_f5_khz":[-130.005,-32.757],
 "rival_two_harmonic_primary_khz":[-129.363,-32.715],
 "candidate_reversal_f3_minus_f1_khz":[-.264,.264],
 "candidate_anchor_f5_khz":[14368.277,14479.389],
 "rival_fundamental_only_anchor_f5_khz":[14407.178,14489.109]
}
def obs(delta=-80):
 rows=[]
 for i in range(1,8):
  v=14.430
  if i==7:v+=(delta/1000)
  rows.append({"measurement_id":i,"zero_crossing_mhz":v,"stat_mhz":.003,"thermal_sys_mhz":.003})
 return {"rows":rows}

class TestScore(unittest.TestCase):
 def test_candidate_pass_rival_rejected(self):
  s=score(F,obs(-80)); self.assertEqual(s["verdict"],"PASS"); self.assertEqual(s["fundamental_only_rival"],"REJECTED")
 def test_candidate_fail(self):
  self.assertEqual(score(F,obs(80))["verdict"],"FAIL_CANDIDATE")
 def test_missing_invalid(self):
  o=obs(); o["rows"].pop(); self.assertEqual(score(F,o)["verdict"],"INVALID")

if __name__=="__main__": unittest.main()
