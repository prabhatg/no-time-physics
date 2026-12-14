import Std
namespace Data159
set_option maxHeartbeats 3000000
set_option maxRecDepth 4096
def discr (a b c : Int) := b*b - 4*a*c
def resultant (a b c d e f : Int) :=
  (a*f-c*d)*(a*f-c*d)-(a*e-b*d)*(b*f-c*e)
theorem force_p10009_012 : ((470+5856+1723:Int)%10009 = 8049) ∧ (8049:Int)%10009 ≠ 0 := by decide +kernel
#print axioms force_p10009_012
theorem second_p10009_012 : ((5540+2881+4036:Int)%10009 = 2448) ∧ (2448:Int)%10009 ≠ 0 := by decide +kernel
#print axioms second_p10009_012
theorem roots_p10009_012 : (470:Int)%10009 ≠ 0 ∧ (1723:Int)%10009 ≠ 0 ∧ discr 470 5856 1723 % 10009 ≠ 0 := by decide +kernel
#print axioms roots_p10009_012
theorem coprime_p10009_012 : resultant 470 5856 1723 5540 2881 4036 % 10009 ≠ 0 := by decide +kernel
#print axioms coprime_p10009_012
theorem force_p10009_013 : ((6986+6082+7483:Int)%10009 = 533) ∧ (533:Int)%10009 ≠ 0 := by decide +kernel
#print axioms force_p10009_013
theorem second_p10009_013 : ((3734+8049+5171:Int)%10009 = 6945) ∧ (6945:Int)%10009 ≠ 0 := by decide +kernel
#print axioms second_p10009_013
theorem roots_p10009_013 : (6986:Int)%10009 ≠ 0 ∧ (7483:Int)%10009 ≠ 0 ∧ discr 6986 6082 7483 % 10009 ≠ 0 := by decide +kernel
#print axioms roots_p10009_013
theorem coprime_p10009_013 : resultant 6986 6082 7483 3734 8049 5171 % 10009 ≠ 0 := by decide +kernel
#print axioms coprime_p10009_013
theorem force_p10009_023 : ((6986+3748+5863:Int)%10009 = 6588) ∧ (6588:Int)%10009 ≠ 0 := by decide +kernel
#print axioms force_p10009_023
theorem second_p10009_023 : ((3734+9142+2210:Int)%10009 = 5077) ∧ (5077:Int)%10009 ≠ 0 := by decide +kernel
#print axioms second_p10009_023
theorem roots_p10009_023 : (6986:Int)%10009 ≠ 0 ∧ (5863:Int)%10009 ≠ 0 ∧ discr 6986 3748 5863 % 10009 ≠ 0 := by decide +kernel
#print axioms roots_p10009_023
theorem coprime_p10009_023 : resultant 6986 3748 5863 3734 9142 2210 % 10009 ≠ 0 := by decide +kernel
#print axioms coprime_p10009_023
theorem force_p10009_123 : ((4517+232+6801:Int)%10009 = 1541) ∧ (1541:Int)%10009 ≠ 0 := by decide +kernel
#print axioms force_p10009_123
theorem second_p10009_123 : ((7248+5074+1799:Int)%10009 = 4112) ∧ (4112:Int)%10009 ≠ 0 := by decide +kernel
#print axioms second_p10009_123
theorem roots_p10009_123 : (4517:Int)%10009 ≠ 0 ∧ (6801:Int)%10009 ≠ 0 ∧ discr 4517 232 6801 % 10009 ≠ 0 := by decide +kernel
#print axioms roots_p10009_123
theorem coprime_p10009_123 : resultant 4517 232 6801 7248 5074 1799 % 10009 ≠ 0 := by decide +kernel
#print axioms coprime_p10009_123
theorem force_p10039_012 : ((9261+4613+2568:Int)%10039 = 6403) ∧ (6403:Int)%10039 ≠ 0 := by decide +kernel
#print axioms force_p10039_012
theorem second_p10039_012 : ((5783+3769+3846:Int)%10039 = 3359) ∧ (3359:Int)%10039 ≠ 0 := by decide +kernel
#print axioms second_p10039_012
theorem roots_p10039_012 : (9261:Int)%10039 ≠ 0 ∧ (2568:Int)%10039 ≠ 0 ∧ discr 9261 4613 2568 % 10039 ≠ 0 := by decide +kernel
#print axioms roots_p10039_012
theorem coprime_p10039_012 : resultant 9261 4613 2568 5783 3769 3846 % 10039 ≠ 0 := by decide +kernel
#print axioms coprime_p10039_012
theorem force_p10039_013 : ((6323+9482+6477:Int)%10039 = 2204) ∧ (2204:Int)%10039 ≠ 0 := by decide +kernel
#print axioms force_p10039_013
theorem second_p10039_013 : ((542+7616+4046:Int)%10039 = 2165) ∧ (2165:Int)%10039 ≠ 0 := by decide +kernel
#print axioms second_p10039_013
theorem roots_p10039_013 : (6323:Int)%10039 ≠ 0 ∧ (6477:Int)%10039 ≠ 0 ∧ discr 6323 9482 6477 % 10039 ≠ 0 := by decide +kernel
#print axioms roots_p10039_013
theorem coprime_p10039_013 : resultant 6323 9482 6477 542 7616 4046 % 10039 ≠ 0 := by decide +kernel
#print axioms coprime_p10039_013
theorem force_p10039_023 : ((6323+4361+5680:Int)%10039 = 6325) ∧ (6325:Int)%10039 ≠ 0 := by decide +kernel
#print axioms force_p10039_023
theorem second_p10039_023 : ((542+8151+6614:Int)%10039 = 5268) ∧ (5268:Int)%10039 ≠ 0 := by decide +kernel
#print axioms second_p10039_023
theorem roots_p10039_023 : (6323:Int)%10039 ≠ 0 ∧ (5680:Int)%10039 ≠ 0 ∧ discr 6323 4361 5680 % 10039 ≠ 0 := by decide +kernel
#print axioms roots_p10039_023
theorem coprime_p10039_023 : resultant 6323 4361 5680 542 8151 6614 % 10039 ≠ 0 := by decide +kernel
#print axioms coprime_p10039_023
theorem force_p10039_123 : ((1068+8221+4790:Int)%10039 = 4040) ∧ (4040:Int)%10039 ≠ 0 := by decide +kernel
#print axioms force_p10039_123
theorem second_p10039_123 : ((1459+4614+1371:Int)%10039 = 7444) ∧ (7444:Int)%10039 ≠ 0 := by decide +kernel
#print axioms second_p10039_123
theorem roots_p10039_123 : (1068:Int)%10039 ≠ 0 ∧ (4790:Int)%10039 ≠ 0 ∧ discr 1068 8221 4790 % 10039 ≠ 0 := by decide +kernel
#print axioms roots_p10039_123
theorem coprime_p10039_123 : resultant 1068 8221 4790 1459 4614 1371 % 10039 ≠ 0 := by decide +kernel
#print axioms coprime_p10039_123
-- columns 0 and 4
theorem independent10009 : (1268*3271-1383*9349:Int)%10009 ≠ 0 := by decide +kernel
#print axioms independent10009
-- columns 0 and 4
theorem independent10039 : (1668*5965-9173*5511:Int)%10039 ≠ 0 := by decide +kernel
#print axioms independent10039
theorem simpleGraph : (1673360050630797022047113795451459284198895614798743643558617500:Int) % 7 = 4 := by decide +kernel
#print axioms simpleGraph
theorem mixedShear : (129167000:Int)%7 = 4 ∧ (-77060225:Int)%7 = 3 ∧ (192885495:Int)%7=5 := by decide +kernel
#print axioms mixedShear
theorem euler_023_10009_0 : discr 6986 3748 5863 % 10009 = 6526 ∧ (6526*6526:Int) % 10009 = 381 ∧ (381*381:Int) % 10009 = 5035 ∧ (1*5035:Int) % 10009 = 5035 ∧ (5035*5035:Int) % 10009 = 8437 ∧ (5035*8437:Int) % 10009 = 2099 ∧ (8437*8437:Int) % 10009 = 8970 ∧ (8970*8970:Int) % 10009 = 8558 ∧ (8558*8558:Int) % 10009 = 3511 ∧ (3511*3511:Int) % 10009 = 6042 ∧ (2099*6042:Int) % 10009 = 755 ∧ (6042*6042:Int) % 10009 = 2941 ∧ (755*2941:Int) % 10009 = 8466 ∧ (2941*2941:Int) % 10009 = 1705 ∧ (8466*1705:Int) % 10009 = 1552 ∧ (1705*1705:Int) % 10009 = 4415 ∧ (4415*4415:Int) % 10009 = 4702 ∧ (4702*4702:Int) % 10009 = 8932 ∧ (1552*8932:Int) % 10009 = 10008 := by decide +kernel
#print axioms euler_023_10009_0
theorem euler_012_10009_1 : discr 6986 7887 4607 % 10009 = 6593 ∧ (6593*6593:Int) % 10009 = 8571 ∧ (8571*8571:Int) % 10009 = 5990 ∧ (1*5990:Int) % 10009 = 5990 ∧ (5990*5990:Int) % 10009 = 7844 ∧ (5990*7844:Int) % 10009 = 3314 ∧ (7844*7844:Int) % 10009 = 3013 ∧ (3013*3013:Int) % 10009 = 6 ∧ (6*6:Int) % 10009 = 36 ∧ (36*36:Int) % 10009 = 1296 ∧ (3314*1296:Int) % 10009 = 1083 ∧ (1296*1296:Int) % 10009 = 8113 ∧ (1083*8113:Int) % 10009 = 8486 ∧ (8113*8113:Int) % 10009 = 1585 ∧ (8486*1585:Int) % 10009 = 8223 ∧ (1585*1585:Int) % 10009 = 9975 ∧ (9975*9975:Int) % 10009 = 1156 ∧ (1156*1156:Int) % 10009 = 5139 ∧ (8223*5139:Int) % 10009 = 10008 := by decide +kernel
#print axioms euler_012_10009_1
theorem euler_013_10009_1 : discr 470 1191 4244 % 10009 = 5665 ∧ (5665*5665:Int) % 10009 = 3371 ∧ (3371*3371:Int) % 10009 = 3426 ∧ (1*3426:Int) % 10009 = 3426 ∧ (3426*3426:Int) % 10009 = 6928 ∧ (3426*6928:Int) % 10009 = 3989 ∧ (6928*6928:Int) % 10009 = 4029 ∧ (4029*4029:Int) % 10009 = 8252 ∧ (8252*8252:Int) % 10009 = 4277 ∧ (4277*4277:Int) % 10009 = 6286 ∧ (3989*6286:Int) % 10009 = 2309 ∧ (6286*6286:Int) % 10009 = 8273 ∧ (2309*8273:Int) % 10009 = 5185 ∧ (8273*8273:Int) % 10009 = 987 ∧ (5185*987:Int) % 10009 = 2996 ∧ (987*987:Int) % 10009 = 3296 ∧ (3296*3296:Int) % 10009 = 3851 ∧ (3851*3851:Int) % 10009 = 6872 ∧ (2996*6872:Int) % 10009 = 10008 := by decide +kernel
#print axioms euler_013_10009_1
theorem euler_123_10039_0 : discr 1068 8221 4790 % 10039 = 8934 ∧ (1*8934:Int) % 10039 = 8934 ∧ (8934*8934:Int) % 10039 = 6306 ∧ (8934*6306:Int) % 10039 = 8975 ∧ (6306*6306:Int) % 10039 = 1157 ∧ (1157*1157:Int) % 10039 = 3462 ∧ (8975*3462:Int) % 10039 = 745 ∧ (3462*3462:Int) % 10039 = 8917 ∧ (745*8917:Int) % 10039 = 7386 ∧ (8917*8917:Int) % 10039 = 4009 ∧ (4009*4009:Int) % 10039 = 9681 ∧ (9681*9681:Int) % 10039 = 7696 ∧ (7386*7696:Int) % 10039 = 1838 ∧ (7696*7696:Int) % 10039 = 8355 ∧ (1838*8355:Int) % 10039 = 6859 ∧ (8355*8355:Int) % 10039 = 4858 ∧ (6859*4858:Int) % 10039 = 1581 ∧ (4858*4858:Int) % 10039 = 8514 ∧ (8514*8514:Int) % 10039 = 6616 ∧ (6616*6616:Int) % 10039 = 1416 ∧ (1581*1416:Int) % 10039 = 10038 := by decide +kernel
#print axioms euler_123_10039_0
end Data159
