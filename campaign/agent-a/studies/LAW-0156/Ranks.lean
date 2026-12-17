import Std
namespace Rank156
set_option maxRecDepth 8192
set_option maxHeartbeats 4000000
def good (a b c d e f g h i : Int) : Bool :=
  (a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)) % 10009 != 0

theorem root : (( 1044 : Int)^2 + 1044 +1)%10009=0 := by decide +kernel
#print axioms root
-- Projected product with output character (0, 1) inputs in lexicographic order.
theorem block01 :
    good 816 1077 9739 1739 3138 2114 2900 3386 829 = true ∧
    good 816 1739 2900 1077 3138 3386 9739 2114 829 = true ∧
    good 8174 9960 2827 9960 2890 2933 2827 2933 3148 = true ∧
    good 2071 9590 1696 6569 9361 836 1268 3719 5470 = true ∧
    good 9241 8715 1075 2719 5217 827 3817 9895 1203 = true ∧
    good 242 3454 4405 850 2521 13 8020 9899 11 = true ∧
    good 9241 2719 3817 8715 5217 9895 1075 827 1203 = true ∧
    good 2071 6569 1268 9590 9361 3719 1696 836 5470 = true ∧
    good 242 850 8020 3454 2521 9899 4405 13 11 = true := by decide +kernel
#print axioms block01
-- Projected product with output character (0, 2) inputs in lexicographic order.
theorem block02 :
    good 7610 4262 2593 718 5826 3988 8303 3537 6880 = true ∧
    good 5048 9112 1015 9112 5365 9676 1015 9676 1767 = true ∧
    good 7610 718 8303 4262 5826 3537 2593 3988 6880 = true ∧
    good 3963 846 2688 3158 8972 2582 6012 8721 9056 = true ∧
    good 5721 7634 1231 6988 1727 5414 7111 5772 8789 = true ∧
    good 461 9987 1011 8755 6064 7703 4076 1922 3409 = true ∧
    good 461 8755 4076 9987 6064 1922 1011 7703 3409 = true ∧
    good 5721 6988 7111 7634 1727 5772 1231 5414 8789 = true ∧
    good 3963 3158 6012 846 8972 8721 2688 2582 9056 = true := by decide +kernel
#print axioms block02
-- Projected product with output character (1, 0) inputs in lexicographic order.
theorem block10 :
    good 8067 6382 9714 6931 5793 3726 2996 3221 9277 = true ∧
    good 8933 3491 8242 737 4302 1370 9208 9146 8421 = true ∧
    good 9530 2917 9101 5837 8108 4306 5079 5255 2723 = true ∧
    good 8067 6931 2996 6382 5793 3221 9714 3726 9277 = true ∧
    good 9530 5837 5079 2917 8108 5255 9101 4306 2723 = true ∧
    good 8933 737 9208 3491 4302 9146 8242 1370 8421 = true ∧
    good 829 9326 6159 9326 1704 9977 6159 9977 6858 = true ∧
    good 8509 3302 3022 2372 3910 6665 560 3472 5277 = true ∧
    good 8509 2372 560 3302 3910 3472 3022 6665 5277 = true := by decide +kernel
#print axioms block10
-- Projected product with output character (1, 1) inputs in lexicographic order.
theorem block11 :
    good 3295 930 8557 8870 5028 3688 2195 981 9471 = true ∧
    good 270 7442 754 7368 808 6812 9391 9701 9049 = true ∧
    good 6221 9790 4426 5625 8946 7891 4233 1680 7939 = true ∧
    good 270 7368 9391 7442 808 9701 754 6812 9049 = true ∧
    good 3295 8870 2195 930 5028 981 8557 3688 9471 = true ∧
    good 6221 5625 4233 9790 8946 1680 4426 7891 7939 = true ∧
    good 594 547 3735 2792 8709 1371 8725 8648 8489 = true ∧
    good 594 2792 8725 547 8709 8648 3735 1371 8489 = true ∧
    good 5190 9235 3015 9235 8558 5189 3015 5189 7689 = true := by decide +kernel
#print axioms block11
-- Projected product with output character (1, 2) inputs in lexicographic order.
theorem block12 :
    good 6306 7115 4578 5804 8397 3928 90 1694 32 = true ∧
    good 5110 5526 8380 9350 3005 1839 9292 1482 8080 = true ∧
    good 6829 3895 2355 7136 3955 8495 5601 363 1233 = true ∧
    good 6829 7136 5601 3895 3955 363 2355 8495 1233 = true ∧
    good 5110 9350 9292 5526 3005 1482 8380 1839 8080 = true ∧
    good 6306 5804 90 7115 8397 1694 4578 3928 32 = true ∧
    good 5395 8870 8252 3413 9329 1086 7391 6486 1603 = true ∧
    good 6611 7843 759 7843 656 8351 759 8351 6726 = true ∧
    good 5395 3413 7391 8870 9329 6486 8252 1086 1603 = true := by decide +kernel
#print axioms block12
-- Projected product with output character (2, 0) inputs in lexicographic order.
theorem block20 :
    good 8961 3050 1054 5203 669 4534 6846 3729 3735 = true ∧
    good 6552 7822 2314 5887 4060 2417 3977 9917 335 = true ∧
    good 9846 6913 2807 5576 5414 4871 3822 2270 2494 = true ∧
    good 5715 9438 3404 9438 8545 5973 3404 5973 9994 = true ∧
    good 7239 4293 5280 4225 9629 5196 4520 9457 6240 = true ∧
    good 7239 4225 4520 4293 9629 9457 5280 5196 6240 = true ∧
    good 8961 5203 6846 3050 669 3729 1054 4534 3735 = true ∧
    good 9846 5576 3822 6913 5414 2270 2807 4871 2494 = true ∧
    good 6552 5887 3977 7822 4060 9917 2314 2417 335 = true := by decide +kernel
#print axioms block20
-- Projected product with output character (2, 1) inputs in lexicographic order.
theorem block21 :
    good 4230 7982 5223 5815 2426 5230 610 7860 2067 = true ∧
    good 4054 1113 6814 9740 8574 5024 7405 8934 1034 = true ∧
    good 2555 9090 9034 8328 6829 5055 3375 7883 5846 = true ∧
    good 3089 9563 9034 6411 6735 9479 4229 4646 6599 = true ∧
    good 3089 6411 4229 9563 6735 4646 9034 9479 6599 = true ∧
    good 175 9184 9253 9184 3872 696 9253 696 3588 = true ∧
    good 4054 9740 7405 1113 8574 8934 6814 5024 1034 = true ∧
    good 4230 5815 610 7982 2426 7860 5223 5230 2067 = true ∧
    good 2555 8328 3375 9090 6829 7883 9034 5055 5846 = true := by decide +kernel
#print axioms block21
-- Projected product with output character (2, 2) inputs in lexicographic order.
theorem block22 :
    good 9705 9084 2162 5545 4502 6638 4115 2997 3572 = true ∧
    good 6911 8348 1469 9480 1852 4141 8008 5170 9447 = true ∧
    good 8316 5173 5327 4871 1274 3083 929 7753 6297 = true ∧
    good 1475 3901 8414 7138 8455 7714 9926 9740 5408 = true ∧
    good 6801 8007 2028 8007 6032 4920 2028 4920 6392 = true ∧
    good 1475 7138 9926 3901 8455 9740 8414 7714 5408 = true ∧
    good 8316 4871 929 5173 1274 7753 5327 3083 6297 = true ∧
    good 6911 9480 8008 8348 1852 5170 1469 4141 9447 = true ∧
    good 9705 5545 4115 9084 4502 2997 2162 6638 3572 = true := by decide +kernel
#print axioms block22
end Rank156
