-- exact minor input [[('48250', '-47668'), ('-37338', '-55120')], [('-37338', '-55120'), ('-110126', '-66788')]]
-- exact minor input [[('-37732', '1012'), ('81166', '9826')], [('25420', '19612'), ('-43338', '8462')]]
import Std
namespace Tests
set_option maxRecDepth 8192
set_option maxHeartbeats 3000000
def det (a b c d e f g h i : Int) := a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)

theorem case10009_0_1_1_0_QQQL : ((1500:Int)*6923-6398*6223) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_1_1_0_QQQL
-- columns (0, 1, 3)
theorem case10009_0_1_1_1_QQQL : (det 9234 2107 2815 492 628 5411 2061 6146 3972) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_1_1_1_QQQL
-- columns (0, 1, 3)
theorem case10009_0_1_1_1_uude : (det 6628 1535 2414 7236 6743 7511 4956 5906 537) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_1_1_1_uude
-- columns (0, 1, 3)
theorem case10009_0_1_1_1_uddN : (det 8418 4082 1357 3484 175 4765 4192 2154 2222) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_1_1_1_uddN
-- columns (0, 1, 3)
theorem case10009_0_1_1_2_QQQL : (det 6669 5450 8545 4574 6710 6879 7511 1491 133) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_1_1_2_QQQL
-- columns (0, 1, 3)
theorem case10009_0_1_1_2_uude : (det 4008 4515 5658 7259 5915 3212 1575 8949 326) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_1_1_2_uude
-- columns (0, 1, 3)
theorem case10009_0_1_1_2_uddN : (det 4327 3330 1396 6727 9913 1057 9585 3764 9859) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_1_1_2_uddN
theorem case10009_0_1_2_0_QQQL : ((9969:Int)*8804-6398*4599) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_1_2_0_QQQL
-- columns (0, 1, 3)
theorem case10009_0_1_2_1_QQQL : (det 1801 7532 9552 2090 3311 3824 8146 1642 5003) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_1_2_1_QQQL
-- columns (0, 1, 3)
theorem case10009_0_1_2_1_uude : (det 7330 2451 8278 52 950 3187 2173 6568 360) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_1_2_1_uude
-- columns (0, 1, 3)
theorem case10009_0_1_2_1_uddN : (det 6366 8756 6243 4064 1674 2533 3739 5142 6978) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_1_2_1_uddN
-- columns (0, 1, 3)
theorem case10009_0_1_2_2_QQQL : (det 6446 6421 2945 2983 1428 8507 2351 3283 5759) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_1_2_2_QQQL
-- columns (0, 1, 3)
theorem case10009_0_1_2_2_uude : (det 3377 957 6554 6772 417 1616 8447 9482 5875) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_1_2_2_uude
-- columns (0, 1, 3)
theorem case10009_0_1_2_2_uddN : (det 293 3789 6407 3647 2752 4874 8230 734 1463) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_1_2_2_uddN
theorem case10009_0_2_1_0_QQQL : ((1500:Int)*6923-6398*6223) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_2_1_0_QQQL
-- columns (0, 1, 3)
theorem case10009_0_2_1_1_QQQL : (det 9234 2107 2815 492 628 5411 2061 6146 3972) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_2_1_1_QQQL
-- columns (0, 1, 3)
theorem case10009_0_2_1_1_uude : (det 8418 4082 1357 3484 175 4765 4192 2154 2222) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_2_1_1_uude
-- columns (0, 1, 3)
theorem case10009_0_2_1_1_uddN : (det 6628 1535 2414 7236 6743 7511 4956 5906 537) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_2_1_1_uddN
-- columns (0, 1, 3)
theorem case10009_0_2_1_2_QQQL : (det 6669 5450 8545 4574 6710 6879 7511 1491 133) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_2_1_2_QQQL
-- columns (0, 1, 3)
theorem case10009_0_2_1_2_uude : (det 4327 3330 1396 6727 9913 1057 9585 3764 9859) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_2_1_2_uude
-- columns (0, 1, 3)
theorem case10009_0_2_1_2_uddN : (det 4008 4515 5658 7259 5915 3212 1575 8949 326) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_2_1_2_uddN
theorem case10009_0_2_2_0_QQQL : ((9969:Int)*8804-6398*4599) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_2_2_0_QQQL
-- columns (0, 1, 3)
theorem case10009_0_2_2_1_QQQL : (det 1801 7532 9552 2090 3311 3824 8146 1642 5003) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_2_2_1_QQQL
-- columns (0, 1, 3)
theorem case10009_0_2_2_1_uude : (det 6366 8756 6243 4064 1674 2533 3739 5142 6978) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_2_2_1_uude
-- columns (0, 1, 3)
theorem case10009_0_2_2_1_uddN : (det 7330 2451 8278 52 950 3187 2173 6568 360) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_2_2_1_uddN
-- columns (0, 1, 3)
theorem case10009_0_2_2_2_QQQL : (det 6446 6421 2945 2983 1428 8507 2351 3283 5759) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_2_2_2_QQQL
-- columns (0, 1, 3)
theorem case10009_0_2_2_2_uude : (det 293 3789 6407 3647 2752 4874 8230 734 1463) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_2_2_2_uude
-- columns (0, 1, 3)
theorem case10009_0_2_2_2_uddN : (det 3377 957 6554 6772 417 1616 8447 9482 5875) % 10009 ≠ 0 := by decide +kernel
#print axioms case10009_0_2_2_2_uddN
theorem case10039_0_1_1_0_QQQL : ((1345:Int)*3861-8987*6385) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_1_1_0_QQQL
-- columns (0, 1, 3)
theorem case10039_0_1_1_1_QQQL : (det 2647 820 3748 1599 1888 2691 9812 753 1498) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_1_1_1_QQQL
-- columns (0, 1, 3)
theorem case10039_0_1_1_1_uude : (det 3653 8591 9711 9121 9821 6359 219 9837 9943) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_1_1_1_uude
-- columns (0, 1, 3)
theorem case10039_0_1_1_1_uddN : (det 8320 4628 4036 9651 5446 6356 241 9011 9015) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_1_1_1_uddN
-- columns (0, 1, 3)
theorem case10039_0_1_1_2_QQQL : (det 5633 8031 6822 5894 2259 1801 1386 7395 5665) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_1_1_2_QQQL
-- columns (0, 1, 3)
theorem case10039_0_1_1_2_uude : (det 9330 39 6050 7432 8095 6706 41 5938 5736) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_1_1_2_uude
-- columns (0, 1, 3)
theorem case10039_0_1_1_2_uddN : (det 3424 1952 3852 7135 3823 4849 7765 7464 2379) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_1_1_2_uddN
theorem case10039_0_1_2_0_QQQL : ((9527:Int)*1824-8987*4007) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_1_2_0_QQQL
-- columns (0, 1, 3)
theorem case10039_0_1_2_1_QQQL : (det 7545 5360 453 1526 3686 8961 9309 6310 7611) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_1_2_1_QQQL
-- columns (0, 1, 3)
theorem case10039_0_1_2_1_uude : (det 5513 3341 732 4857 429 963 7509 3235 4233) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_1_2_1_uude
-- columns (0, 1, 3)
theorem case10039_0_1_2_1_uddN : (det 7037 7160 4839 8876 3594 6178 5979 317 6382) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_1_2_1_uddN
-- columns (0, 1, 3)
theorem case10039_0_1_2_2_QQQL : (det 6830 6658 3722 7118 9936 5681 6677 1135 2927) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_1_2_2_QQQL
-- columns (0, 1, 3)
theorem case10039_0_1_2_2_uude : (det 7224 4083 291 2083 2445 6719 5951 2446 662) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_1_2_2_uude
-- columns (0, 1, 3)
theorem case10039_0_1_2_2_uddN : (det 8752 5273 9628 7341 5156 8112 6880 3992 7694) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_1_2_2_uddN
theorem case10039_0_2_1_0_QQQL : ((1345:Int)*3861-8987*6385) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_2_1_0_QQQL
-- columns (0, 1, 3)
theorem case10039_0_2_1_1_QQQL : (det 2647 820 3748 1599 1888 2691 9812 753 1498) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_2_1_1_QQQL
-- columns (0, 1, 3)
theorem case10039_0_2_1_1_uude : (det 8320 4628 4036 9651 5446 6356 241 9011 9015) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_2_1_1_uude
-- columns (0, 1, 3)
theorem case10039_0_2_1_1_uddN : (det 3653 8591 9711 9121 9821 6359 219 9837 9943) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_2_1_1_uddN
-- columns (0, 1, 3)
theorem case10039_0_2_1_2_QQQL : (det 5633 8031 6822 5894 2259 1801 1386 7395 5665) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_2_1_2_QQQL
-- columns (0, 1, 3)
theorem case10039_0_2_1_2_uude : (det 3424 1952 3852 7135 3823 4849 7765 7464 2379) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_2_1_2_uude
-- columns (0, 1, 3)
theorem case10039_0_2_1_2_uddN : (det 9330 39 6050 7432 8095 6706 41 5938 5736) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_2_1_2_uddN
theorem case10039_0_2_2_0_QQQL : ((9527:Int)*1824-8987*4007) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_2_2_0_QQQL
-- columns (0, 1, 3)
theorem case10039_0_2_2_1_QQQL : (det 7545 5360 453 1526 3686 8961 9309 6310 7611) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_2_2_1_QQQL
-- columns (0, 1, 3)
theorem case10039_0_2_2_1_uude : (det 7037 7160 4839 8876 3594 6178 5979 317 6382) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_2_2_1_uude
-- columns (0, 1, 3)
theorem case10039_0_2_2_1_uddN : (det 5513 3341 732 4857 429 963 7509 3235 4233) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_2_2_1_uddN
-- columns (0, 1, 3)
theorem case10039_0_2_2_2_QQQL : (det 6830 6658 3722 7118 9936 5681 6677 1135 2927) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_2_2_2_QQQL
-- columns (0, 1, 3)
theorem case10039_0_2_2_2_uude : (det 8752 5273 9628 7341 5156 8112 6880 3992 7694) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_2_2_2_uude
-- columns (0, 1, 3)
theorem case10039_0_2_2_2_uddN : (det 7224 4083 291 2083 2445 6719 5951 2446 662) % 10039 ≠ 0 := by decide +kernel
#print axioms case10039_0_2_2_2_uddN
end Tests
