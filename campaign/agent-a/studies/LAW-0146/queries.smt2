; 1111 sector 0 forbid larger minor
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun edge_0_20 () Bool)
(declare-fun edge_0_19 () Bool)
(declare-fun edge_1_5 () Bool)
(declare-fun edge_1_11 () Bool)
(assert
 (<= (+ (ite edge_0_19 1 0) (ite edge_0_20 1 0)) 1))
(assert
 (<= (+ (ite edge_1_11 1 0) (ite edge_1_5 1 0)) 1))
(assert
 (<= (+ (ite edge_1_11 1 0)) 1))
(assert
 (<= (+ (ite edge_0_19 1 0)) 1))
(assert
 (<= (+ (ite edge_0_20 1 0)) 1))
(assert
 (<= (+ (ite edge_1_5 1 0)) 1))
(assert
 (let ((?x16 (ite edge_1_5 1 0)))
(let ((?x15 (ite edge_1_11 1 0)))
(let ((?x12 (ite edge_0_20 1 0)))
(let ((?x31 (+ 0 (+ (+ (+ (+ 0 (ite edge_0_19 1 0)) ?x12) ?x15) ?x16))))
(> ?x31 2))))))
(check-sat)

; 1111 sector 0 matching
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun edge_0_20 () Bool)
(declare-fun edge_0_19 () Bool)
(declare-fun edge_1_5 () Bool)
(declare-fun edge_1_11 () Bool)
(assert
 (<= (+ (ite edge_0_19 1 0) (ite edge_0_20 1 0)) 1))
(assert
 (<= (+ (ite edge_1_11 1 0) (ite edge_1_5 1 0)) 1))
(assert
 (<= (+ (ite edge_1_11 1 0)) 1))
(assert
 (<= (+ (ite edge_0_19 1 0)) 1))
(assert
 (<= (+ (ite edge_0_20 1 0)) 1))
(assert
 (<= (+ (ite edge_1_5 1 0)) 1))
(assert
 (let ((?x16 (ite edge_1_5 1 0)))
(let ((?x15 (ite edge_1_11 1 0)))
(let ((?x12 (ite edge_0_20 1 0)))
(let ((?x31 (+ 0 (+ (+ (+ (+ 0 (ite edge_0_19 1 0)) ?x12) ?x15) ?x16))))
(= ?x31 2))))))
(check-sat)

; 1111 sector 1 forbid larger minor
(reset)
; benchmark generated from python API
(set-info :status unknown)
(assert
 (let ((?x13 (+ 0 0)))
(> ?x13 0)))
(check-sat)

; 1111 sector 1 matching
(reset)
; benchmark generated from python API
(set-info :status unknown)
(assert
 (let ((?x13 (+ 0 0)))
(= ?x13 0)))
(check-sat)

; 1111 sector 2 forbid larger minor
(reset)
; benchmark generated from python API
(set-info :status unknown)
(assert
 (let ((?x13 (+ 0 0)))
(> ?x13 0)))
(check-sat)

; 1111 sector 2 matching
(reset)
; benchmark generated from python API
(set-info :status unknown)
(assert
 (let ((?x13 (+ 0 0)))
(= ?x13 0)))
(check-sat)

; 1111 full lift
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun l () Int)
(declare-fun q () Int)
(declare-fun r () Int)
(assert
 (<= l 2))
(assert
 (<= q 0))
(assert
 (<= r 0))
(assert
 (= (+ (+ l q) r) 14))
(check-sat)

; 1111 twenty
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun h () Int)
(assert
 (= (+ 442 h) 458))
(assert
 (= h 20))
(check-sat)

; 2211 sector 0 forbid larger minor
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun edge_0_20 () Bool)
(declare-fun edge_0_19 () Bool)
(declare-fun edge_1_5 () Bool)
(declare-fun edge_1_11 () Bool)
(assert
 (<= (+ (ite edge_0_19 1 0) (ite edge_0_20 1 0)) 1))
(assert
 (<= (+ (ite edge_1_11 1 0) (ite edge_1_5 1 0)) 1))
(assert
 (<= (+ (ite edge_1_11 1 0)) 1))
(assert
 (<= (+ (ite edge_0_19 1 0)) 1))
(assert
 (<= (+ (ite edge_0_20 1 0)) 1))
(assert
 (<= (+ (ite edge_1_5 1 0)) 1))
(assert
 (let ((?x23 (ite edge_1_5 1 0)))
(let ((?x28 (ite edge_1_11 1 0)))
(let ((?x8 (ite edge_0_20 1 0)))
(let ((?x53 (+ 0 (+ (+ (+ (+ 0 (ite edge_0_19 1 0)) ?x8) ?x28) ?x23))))
(> ?x53 2))))))
(check-sat)

; 2211 sector 0 matching
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun edge_0_20 () Bool)
(declare-fun edge_0_19 () Bool)
(declare-fun edge_1_5 () Bool)
(declare-fun edge_1_11 () Bool)
(assert
 (<= (+ (ite edge_0_19 1 0) (ite edge_0_20 1 0)) 1))
(assert
 (<= (+ (ite edge_1_11 1 0) (ite edge_1_5 1 0)) 1))
(assert
 (<= (+ (ite edge_1_11 1 0)) 1))
(assert
 (<= (+ (ite edge_0_19 1 0)) 1))
(assert
 (<= (+ (ite edge_0_20 1 0)) 1))
(assert
 (<= (+ (ite edge_1_5 1 0)) 1))
(assert
 (let ((?x23 (ite edge_1_5 1 0)))
(let ((?x28 (ite edge_1_11 1 0)))
(let ((?x8 (ite edge_0_20 1 0)))
(let ((?x53 (+ 0 (+ (+ (+ (+ 0 (ite edge_0_19 1 0)) ?x8) ?x28) ?x23))))
(= ?x53 2))))))
(check-sat)

; 2211 sector 1 forbid larger minor
(reset)
; benchmark generated from python API
(set-info :status unknown)
(assert
 (let ((?x15 (+ 0 0)))
(> ?x15 0)))
(check-sat)

; 2211 sector 1 matching
(reset)
; benchmark generated from python API
(set-info :status unknown)
(assert
 (let ((?x15 (+ 0 0)))
(= ?x15 0)))
(check-sat)

; 2211 sector 2 forbid larger minor
(reset)
; benchmark generated from python API
(set-info :status unknown)
(assert
 (let ((?x15 (+ 0 0)))
(> ?x15 0)))
(check-sat)

; 2211 sector 2 matching
(reset)
; benchmark generated from python API
(set-info :status unknown)
(assert
 (let ((?x15 (+ 0 0)))
(= ?x15 0)))
(check-sat)

; 2211 full lift
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun l () Int)
(declare-fun q () Int)
(declare-fun r () Int)
(assert
 (<= l 2))
(assert
 (<= q 0))
(assert
 (<= r 0))
(assert
 (= (+ (+ l q) r) 14))
(check-sat)

; 2211 twenty
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun h () Int)
(assert
 (= (+ 442 h) 458))
(assert
 (= h 20))
(check-sat)

; 1110 sector 0 forbid larger minor
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun edge_0_18 () Bool)
(declare-fun edge_0_16 () Bool)
(declare-fun edge_1_7 () Bool)
(declare-fun edge_1_2 () Bool)
(declare-fun edge_13_7 () Bool)
(declare-fun edge_13_2 () Bool)
(declare-fun edge_2_22 () Bool)
(declare-fun edge_7_18 () Bool)
(declare-fun edge_7_16 () Bool)
(declare-fun edge_8_22 () Bool)
(assert
 (<= (+ (ite edge_0_16 1 0) (ite edge_0_18 1 0)) 1))
(assert
 (<= (+ (ite edge_1_2 1 0) (ite edge_1_7 1 0)) 1))
(assert
 (<= (+ (ite edge_13_2 1 0) (ite edge_13_7 1 0)) 1))
(assert
 (<= (+ (ite edge_2_22 1 0)) 1))
(assert
 (<= (+ (ite edge_7_16 1 0) (ite edge_7_18 1 0)) 1))
(assert
 (<= (+ (ite edge_8_22 1 0)) 1))
(assert
 (<= (+ (ite edge_0_16 1 0) (ite edge_7_16 1 0)) 1))
(assert
 (<= (+ (ite edge_0_18 1 0) (ite edge_7_18 1 0)) 1))
(assert
 (<= (+ (ite edge_1_2 1 0) (ite edge_13_2 1 0)) 1))
(assert
 (<= (+ (ite edge_2_22 1 0) (ite edge_8_22 1 0)) 1))
(assert
 (<= (+ (ite edge_1_7 1 0) (ite edge_13_7 1 0)) 1))
(assert
 (let ((?x6 (ite edge_8_22 1 0)))
(let ((?x45 (ite edge_7_18 1 0)))
(let ((?x49 (ite edge_7_16 1 0)))
(let ((?x47 (ite edge_2_22 1 0)))
(let ((?x41 (ite edge_13_7 1 0)))
(let ((?x8 (ite edge_13_2 1 0)))
(let ((?x7 (ite edge_1_7 1 0)))
(let ((?x14 (ite edge_1_2 1 0)))
(let ((?x58 (ite edge_0_18 1 0)))
(let ((?x86 (+ (+ (+ (+ (+ 0 (ite edge_0_16 1 0)) ?x58) ?x14) ?x7) ?x8)))
(let ((?x126 (+ 0 (+ (+ (+ (+ (+ ?x86 ?x41) ?x47) ?x49) ?x45) ?x6))))
(> ?x126 5)))))))))))))
(check-sat)

; 1110 sector 0 matching
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun edge_0_18 () Bool)
(declare-fun edge_0_16 () Bool)
(declare-fun edge_1_7 () Bool)
(declare-fun edge_1_2 () Bool)
(declare-fun edge_13_7 () Bool)
(declare-fun edge_13_2 () Bool)
(declare-fun edge_2_22 () Bool)
(declare-fun edge_7_18 () Bool)
(declare-fun edge_7_16 () Bool)
(declare-fun edge_8_22 () Bool)
(assert
 (<= (+ (ite edge_0_16 1 0) (ite edge_0_18 1 0)) 1))
(assert
 (<= (+ (ite edge_1_2 1 0) (ite edge_1_7 1 0)) 1))
(assert
 (<= (+ (ite edge_13_2 1 0) (ite edge_13_7 1 0)) 1))
(assert
 (<= (+ (ite edge_2_22 1 0)) 1))
(assert
 (<= (+ (ite edge_7_16 1 0) (ite edge_7_18 1 0)) 1))
(assert
 (<= (+ (ite edge_8_22 1 0)) 1))
(assert
 (<= (+ (ite edge_0_16 1 0) (ite edge_7_16 1 0)) 1))
(assert
 (<= (+ (ite edge_0_18 1 0) (ite edge_7_18 1 0)) 1))
(assert
 (<= (+ (ite edge_1_2 1 0) (ite edge_13_2 1 0)) 1))
(assert
 (<= (+ (ite edge_2_22 1 0) (ite edge_8_22 1 0)) 1))
(assert
 (<= (+ (ite edge_1_7 1 0) (ite edge_13_7 1 0)) 1))
(assert
 (let ((?x6 (ite edge_8_22 1 0)))
(let ((?x45 (ite edge_7_18 1 0)))
(let ((?x49 (ite edge_7_16 1 0)))
(let ((?x47 (ite edge_2_22 1 0)))
(let ((?x41 (ite edge_13_7 1 0)))
(let ((?x8 (ite edge_13_2 1 0)))
(let ((?x7 (ite edge_1_7 1 0)))
(let ((?x14 (ite edge_1_2 1 0)))
(let ((?x58 (ite edge_0_18 1 0)))
(let ((?x86 (+ (+ (+ (+ (+ 0 (ite edge_0_16 1 0)) ?x58) ?x14) ?x7) ?x8)))
(let ((?x126 (+ 0 (+ (+ (+ (+ (+ ?x86 ?x41) ?x47) ?x49) ?x45) ?x6))))
(= ?x126 5)))))))))))))
(check-sat)

; 1110 sector 1 forbid larger minor
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun edge_4_19 () Bool)
(declare-fun edge_4_17 () Bool)
(declare-fun edge_6_21 () Bool)
(declare-fun edge_6_19 () Bool)
(assert
 (<= (+ (ite edge_4_17 1 0) (ite edge_4_19 1 0)) 1))
(assert
 (<= (+ (ite edge_6_19 1 0) (ite edge_6_21 1 0)) 1))
(assert
 (<= (+ (ite edge_4_17 1 0)) 1))
(assert
 (<= (+ (ite edge_4_19 1 0) (ite edge_6_19 1 0)) 1))
(assert
 (<= (+ (ite edge_6_21 1 0)) 1))
(assert
 (let ((?x40 (ite edge_6_21 1 0)))
(let ((?x55 (ite edge_6_19 1 0)))
(let ((?x12 (ite edge_4_19 1 0)))
(let ((?x59 (+ 0 (+ (+ (+ (+ 0 (ite edge_4_17 1 0)) ?x12) ?x55) ?x40))))
(> ?x59 2))))))
(check-sat)

; 1110 sector 1 matching
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun edge_4_19 () Bool)
(declare-fun edge_4_17 () Bool)
(declare-fun edge_6_21 () Bool)
(declare-fun edge_6_19 () Bool)
(assert
 (<= (+ (ite edge_4_17 1 0) (ite edge_4_19 1 0)) 1))
(assert
 (<= (+ (ite edge_6_19 1 0) (ite edge_6_21 1 0)) 1))
(assert
 (<= (+ (ite edge_4_17 1 0)) 1))
(assert
 (<= (+ (ite edge_4_19 1 0) (ite edge_6_19 1 0)) 1))
(assert
 (<= (+ (ite edge_6_21 1 0)) 1))
(assert
 (let ((?x40 (ite edge_6_21 1 0)))
(let ((?x55 (ite edge_6_19 1 0)))
(let ((?x12 (ite edge_4_19 1 0)))
(let ((?x59 (+ 0 (+ (+ (+ (+ 0 (ite edge_4_17 1 0)) ?x12) ?x55) ?x40))))
(= ?x59 2))))))
(check-sat)

; 1110 sector 2 forbid larger minor
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun edge_10_9 () Bool)
(declare-fun edge_10_4 () Bool)
(declare-fun edge_12_9 () Bool)
(declare-fun edge_12_12 () Bool)
(assert
 (<= (+ (ite edge_10_4 1 0) (ite edge_10_9 1 0)) 1))
(assert
 (<= (+ (ite edge_12_12 1 0) (ite edge_12_9 1 0)) 1))
(assert
 (<= (+ (ite edge_12_12 1 0)) 1))
(assert
 (<= (+ (ite edge_10_4 1 0)) 1))
(assert
 (<= (+ (ite edge_10_9 1 0) (ite edge_12_9 1 0)) 1))
(assert
 (let ((?x34 (ite edge_12_9 1 0)))
(let ((?x57 (ite edge_12_12 1 0)))
(let ((?x35 (ite edge_10_9 1 0)))
(let ((?x28 (+ 0 (+ (+ (+ (+ 0 (ite edge_10_4 1 0)) ?x35) ?x57) ?x34))))
(> ?x28 2))))))
(check-sat)

; 1110 sector 2 matching
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun edge_10_9 () Bool)
(declare-fun edge_10_4 () Bool)
(declare-fun edge_12_9 () Bool)
(declare-fun edge_12_12 () Bool)
(assert
 (<= (+ (ite edge_10_4 1 0) (ite edge_10_9 1 0)) 1))
(assert
 (<= (+ (ite edge_12_12 1 0) (ite edge_12_9 1 0)) 1))
(assert
 (<= (+ (ite edge_12_12 1 0)) 1))
(assert
 (<= (+ (ite edge_10_4 1 0)) 1))
(assert
 (<= (+ (ite edge_10_9 1 0) (ite edge_12_9 1 0)) 1))
(assert
 (let ((?x34 (ite edge_12_9 1 0)))
(let ((?x57 (ite edge_12_12 1 0)))
(let ((?x35 (ite edge_10_9 1 0)))
(let ((?x28 (+ 0 (+ (+ (+ (+ 0 (ite edge_10_4 1 0)) ?x35) ?x57) ?x34))))
(= ?x28 2))))))
(check-sat)

; 1110 full lift
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun l () Int)
(declare-fun q () Int)
(declare-fun r () Int)
(assert
 (<= l 5))
(assert
 (<= q 2))
(assert
 (<= r 2))
(assert
 (= (+ (+ l q) r) 14))
(check-sat)

; 1110 twenty
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun h () Int)
(assert
 (= (+ 434 h) 458))
(assert
 (= h 20))
(check-sat)

; 0111 sector 0 forbid larger minor
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun edge_0_17 () Bool)
(declare-fun edge_0_15 () Bool)
(declare-fun edge_1_5 () Bool)
(declare-fun edge_1_10 () Bool)
(declare-fun edge_13_22 () Bool)
(declare-fun edge_2_17 () Bool)
(declare-fun edge_7_22 () Bool)
(declare-fun edge_8_10 () Bool)
(assert
 (<= (+ (ite edge_0_15 1 0) (ite edge_0_17 1 0)) 1))
(assert
 (<= (+ (ite edge_1_10 1 0) (ite edge_1_5 1 0)) 1))
(assert
 (<= (+ (ite edge_13_22 1 0)) 1))
(assert
 (<= (+ (ite edge_2_17 1 0)) 1))
(assert
 (<= (+ (ite edge_7_22 1 0)) 1))
(assert
 (<= (+ (ite edge_8_10 1 0)) 1))
(assert
 (<= (+ (ite edge_1_10 1 0) (ite edge_8_10 1 0)) 1))
(assert
 (<= (+ (ite edge_0_15 1 0)) 1))
(assert
 (<= (+ (ite edge_0_17 1 0) (ite edge_2_17 1 0)) 1))
(assert
 (<= (+ (ite edge_13_22 1 0) (ite edge_7_22 1 0)) 1))
(assert
 (<= (+ (ite edge_1_5 1 0)) 1))
(assert
 (let ((?x49 (ite edge_8_10 1 0)))
(let ((?x47 (ite edge_7_22 1 0)))
(let ((?x67 (ite edge_2_17 1 0)))
(let ((?x166 (ite edge_13_22 1 0)))
(let ((?x69 (ite edge_1_5 1 0)))
(let ((?x18 (ite edge_1_10 1 0)))
(let ((?x56 (ite edge_0_17 1 0)))
(let ((?x38 (+ (+ (+ (+ (+ 0 (ite edge_0_15 1 0)) ?x56) ?x18) ?x69) ?x166)))
(let ((?x51 (+ 0 (+ (+ (+ ?x38 ?x67) ?x47) ?x49))))
(> ?x51 5)))))))))))
(check-sat)

; 0111 sector 0 matching
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun edge_0_17 () Bool)
(declare-fun edge_0_15 () Bool)
(declare-fun edge_1_5 () Bool)
(declare-fun edge_1_10 () Bool)
(declare-fun edge_13_22 () Bool)
(declare-fun edge_2_17 () Bool)
(declare-fun edge_7_22 () Bool)
(declare-fun edge_8_10 () Bool)
(assert
 (<= (+ (ite edge_0_15 1 0) (ite edge_0_17 1 0)) 1))
(assert
 (<= (+ (ite edge_1_10 1 0) (ite edge_1_5 1 0)) 1))
(assert
 (<= (+ (ite edge_13_22 1 0)) 1))
(assert
 (<= (+ (ite edge_2_17 1 0)) 1))
(assert
 (<= (+ (ite edge_7_22 1 0)) 1))
(assert
 (<= (+ (ite edge_8_10 1 0)) 1))
(assert
 (<= (+ (ite edge_1_10 1 0) (ite edge_8_10 1 0)) 1))
(assert
 (<= (+ (ite edge_0_15 1 0)) 1))
(assert
 (<= (+ (ite edge_0_17 1 0) (ite edge_2_17 1 0)) 1))
(assert
 (<= (+ (ite edge_13_22 1 0) (ite edge_7_22 1 0)) 1))
(assert
 (<= (+ (ite edge_1_5 1 0)) 1))
(assert
 (let ((?x49 (ite edge_8_10 1 0)))
(let ((?x47 (ite edge_7_22 1 0)))
(let ((?x67 (ite edge_2_17 1 0)))
(let ((?x166 (ite edge_13_22 1 0)))
(let ((?x69 (ite edge_1_5 1 0)))
(let ((?x18 (ite edge_1_10 1 0)))
(let ((?x56 (ite edge_0_17 1 0)))
(let ((?x38 (+ (+ (+ (+ (+ 0 (ite edge_0_15 1 0)) ?x56) ?x18) ?x69) ?x166)))
(let ((?x51 (+ 0 (+ (+ (+ ?x38 ?x67) ?x47) ?x49))))
(= ?x51 5)))))))))))
(check-sat)

; 0111 sector 1 forbid larger minor
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun edge_4_19 () Bool)
(declare-fun edge_4_18 () Bool)
(declare-fun edge_9_9 () Bool)
(declare-fun edge_9_13 () Bool)
(assert
 (<= (+ (ite edge_4_18 1 0) (ite edge_4_19 1 0)) 1))
(assert
 (<= (+ (ite edge_9_13 1 0) (ite edge_9_9 1 0)) 1))
(assert
 (<= (+ (ite edge_9_13 1 0)) 1))
(assert
 (<= (+ (ite edge_4_18 1 0)) 1))
(assert
 (<= (+ (ite edge_4_19 1 0)) 1))
(assert
 (<= (+ (ite edge_9_9 1 0)) 1))
(assert
 (let ((?x97 (ite edge_9_9 1 0)))
(let ((?x23 (ite edge_9_13 1 0)))
(let ((?x62 (ite edge_4_19 1 0)))
(let ((?x31 (+ 0 (+ (+ (+ (+ 0 (ite edge_4_18 1 0)) ?x62) ?x23) ?x97))))
(> ?x31 2))))))
(check-sat)

; 0111 sector 1 matching
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun edge_4_19 () Bool)
(declare-fun edge_4_18 () Bool)
(declare-fun edge_9_9 () Bool)
(declare-fun edge_9_13 () Bool)
(assert
 (<= (+ (ite edge_4_18 1 0) (ite edge_4_19 1 0)) 1))
(assert
 (<= (+ (ite edge_9_13 1 0) (ite edge_9_9 1 0)) 1))
(assert
 (<= (+ (ite edge_9_13 1 0)) 1))
(assert
 (<= (+ (ite edge_4_18 1 0)) 1))
(assert
 (<= (+ (ite edge_4_19 1 0)) 1))
(assert
 (<= (+ (ite edge_9_9 1 0)) 1))
(assert
 (let ((?x97 (ite edge_9_9 1 0)))
(let ((?x23 (ite edge_9_13 1 0)))
(let ((?x62 (ite edge_4_19 1 0)))
(let ((?x31 (+ 0 (+ (+ (+ (+ 0 (ite edge_4_18 1 0)) ?x62) ?x23) ?x97))))
(= ?x31 2))))))
(check-sat)

; 0111 sector 2 forbid larger minor
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun edge_10_12 () Bool)
(declare-fun edge_10_11 () Bool)
(declare-fun edge_3_20 () Bool)
(declare-fun edge_3_16 () Bool)
(assert
 (<= (+ (ite edge_10_11 1 0) (ite edge_10_12 1 0)) 1))
(assert
 (<= (+ (ite edge_3_16 1 0) (ite edge_3_20 1 0)) 1))
(assert
 (<= (+ (ite edge_10_11 1 0)) 1))
(assert
 (<= (+ (ite edge_10_12 1 0)) 1))
(assert
 (<= (+ (ite edge_3_16 1 0)) 1))
(assert
 (<= (+ (ite edge_3_20 1 0)) 1))
(assert
 (let ((?x45 (ite edge_3_20 1 0)))
(let ((?x89 (ite edge_3_16 1 0)))
(let ((?x21 (ite edge_10_12 1 0)))
(let ((?x38 (+ 0 (+ (+ (+ (+ 0 (ite edge_10_11 1 0)) ?x21) ?x89) ?x45))))
(> ?x38 2))))))
(check-sat)

; 0111 sector 2 matching
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun edge_10_12 () Bool)
(declare-fun edge_10_11 () Bool)
(declare-fun edge_3_20 () Bool)
(declare-fun edge_3_16 () Bool)
(assert
 (<= (+ (ite edge_10_11 1 0) (ite edge_10_12 1 0)) 1))
(assert
 (<= (+ (ite edge_3_16 1 0) (ite edge_3_20 1 0)) 1))
(assert
 (<= (+ (ite edge_10_11 1 0)) 1))
(assert
 (<= (+ (ite edge_10_12 1 0)) 1))
(assert
 (<= (+ (ite edge_3_16 1 0)) 1))
(assert
 (<= (+ (ite edge_3_20 1 0)) 1))
(assert
 (let ((?x45 (ite edge_3_20 1 0)))
(let ((?x89 (ite edge_3_16 1 0)))
(let ((?x21 (ite edge_10_12 1 0)))
(let ((?x38 (+ 0 (+ (+ (+ (+ 0 (ite edge_10_11 1 0)) ?x21) ?x89) ?x45))))
(= ?x38 2))))))
(check-sat)

; 0111 full lift
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun l () Int)
(declare-fun q () Int)
(declare-fun r () Int)
(assert
 (<= l 5))
(assert
 (<= q 2))
(assert
 (<= r 2))
(assert
 (= (+ (+ l q) r) 14))
(check-sat)

; 0111 twenty
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun h () Int)
(assert
 (= (+ 432 h) 458))
(assert
 (= h 20))
(check-sat)

; gauge only rival
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Int)
(declare-fun b () Int)
(declare-fun c () Int)
(assert
 (= a 6))
(assert
 (= b 4))
(assert
 (= c 4))
(assert
 (= (+ (+ a b) c) 14))
(check-sat)

; blind relative running
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Int)
(declare-fun b () Int)
(declare-fun c () Int)
(assert
 (= a 4))
(assert
 (= b 4))
(assert
 (= c 4))
(assert
 (let ((?x95 (+ b c)))
 (= (+ a b) ?x95)))
(assert
 (let ((?x95 (+ b c)))
(= (+ a c) ?x95)))
(check-sat)

; absolute slopes
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Int)
(declare-fun a () Int)
(declare-fun c () Int)
(assert
 (= (+ a b) 8))
(assert
 (= (+ b c) 8))
(assert
 (= (+ a c) 8))
(assert
 (or (and (distinct a 4) true) (and (distinct b 4) true) (and (distinct c 4) true)))
(check-sat)

; wrong column counts
(reset)
; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Int)
(assert
 (= a 16))
(assert
 (= a 20))
(check-sat)

