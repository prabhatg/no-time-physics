; work
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (- (* a (+ b c)) (+ (* a b) d)) (- (* a c) d)))) (check-sat)
; crossing
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (> a 0) (> b 0) (> c 0) (= (* b d) (* (- 3) a a e)) (> d 0) (= (* c f) (* a e)) (>= f 0))) (check-sat)
; downward_stable
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 1) (= b 1) (= c 1) (= d (- 3)) (= e 1) (= f 1) (= (* b d) (* (- 3) a a e)) (= (* c f) (* a e)))) (check-sat)
; visibility
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (> (* 2 a) (+ 1 (* a a))))) (check-sat)
; positive_enthalpy
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (> a 0) (<= (+ (* a (+ 1 (* a a)) (+ 1 (* a a))) 1 (- (* a a))) 0))) (check-sat)
; crossing_speed
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 16) (- 4)) (distinct (* 4 a) (- 1)))) (check-sat)
; phase_bound
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (+ (* a a) (* b b)) 1) (> (* b b) (* 2 (- 1 a))))) (check-sat)
; common_tick
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 0) (= b 1) (= c 0) (= (+ (* a a) (* b b)) 1) (= c (- 1 (+ (* a a) (* b b)))))) (check-sat)
; mass_dilution
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (> a b) (> b 0) (<= (* a (+ 1 (* a a))) (* b (+ 1 (* b b)))))) (check-sat)
; neutral_exchange
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= (+ a b) (+ a c)) (= c 0) (distinct b 0))) (check-sat)
; spectator_singlet
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= (mod (+ a b) 3) 0) (= b 0) (= a 1))) (check-sat)
; field_identity
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (> a 0) (> b 0) (= (* c a) b) (= (* d b) a) (distinct (* c d) 1))) (check-sat)
; field_control
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 1) (= b 1) (= c 1) (= d (/ 118478 100000)) (= (* c d) (/ 118478 100000)))) (check-sat)
; copies_1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 2 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 4 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 8 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 16 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 32 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 64 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 128 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 256 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 512 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 1024 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 2048 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 4096 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 8192 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 16384 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 32768 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 65536 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 131072 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 262144 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 524288 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 1048576 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 2097152 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 4194304 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 8388608 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 16777216 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 33554432 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 67108864 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 134217728 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 268435456 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 536870912 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_30
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 1073741824 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_31
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 2147483648 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_32
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 4294967296 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_33
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 8589934592 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_34
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 17179869184 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_35
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 34359738368 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_36
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 68719476736 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_37
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 137438953472 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_38
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 274877906944 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_39
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 549755813888 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_40
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 1099511627776 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_41
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 2199023255552 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_42
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 4398046511104 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_43
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 8796093022208 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_44
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 17592186044416 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_45
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 35184372088832 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_46
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 70368744177664 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_47
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 140737488355328 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_48
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 281474976710656 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_49
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 562949953421312 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_50
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 1125899906842624 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_51
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 2251799813685248 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_52
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 4503599627370496 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_53
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 9007199254740992 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_54
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 18014398509481984 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_55
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 36028797018963968 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_56
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 72057594037927936 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_57
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 144115188075855872 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_58
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 288230376151711744 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_59
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 576460752303423488 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_60
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 1152921504606846976 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_61
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 2305843009213693952 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_62
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 4611686018427387904 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_63
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 9223372036854775808 a) 1) (>= (- 1 a) 1))) (check-sat)
; copies_64
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 18446744073709551616 a) 1) (>= (- 1 a) 1))) (check-sat)
; speed_sign_1/100
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 1 100)) (>= (- (* 3 a a) (* 6 a) 1) 0))) (check-sat)
; clump_1/100_2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 1 100)) (= (* b b) 2) (> b 0) (>= (+ 1 a) (* b (+ 1 (* 2 a)))))) (check-sat)
; clump_1/100_100
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 1 100)) (= (* b b) 100) (> b 0) (>= (+ 1 a) (* b (+ 1 (* 100 a)))))) (check-sat)
; speed_sign_1/10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 1 10)) (>= (- (* 3 a a) (* 6 a) 1) 0))) (check-sat)
; clump_1/10_2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 1 10)) (= (* b b) 2) (> b 0) (>= (+ 1 a) (* b (+ 1 (* 2 a)))))) (check-sat)
; clump_1/10_100
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 1 10)) (= (* b b) 100) (> b 0) (>= (+ 1 a) (* b (+ 1 (* 100 a)))))) (check-sat)
; speed_sign_1/4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 1 4)) (>= (- (* 3 a a) (* 6 a) 1) 0))) (check-sat)
; clump_1/4_2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 1 4)) (= (* b b) 2) (> b 0) (>= (+ 1 a) (* b (+ 1 (* 2 a)))))) (check-sat)
; clump_1/4_100
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 1 4)) (= (* b b) 100) (> b 0) (>= (+ 1 a) (* b (+ 1 (* 100 a)))))) (check-sat)
; speed_sign_1/2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 1 2)) (>= (- (* 3 a a) (* 6 a) 1) 0))) (check-sat)
; clump_1/2_2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 1 2)) (= (* b b) 2) (> b 0) (>= (+ 1 a) (* b (+ 1 (* 2 a)))))) (check-sat)
; clump_1/2_100
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 1 2)) (= (* b b) 100) (> b 0) (>= (+ 1 a) (* b (+ 1 (* 100 a)))))) (check-sat)
; speed_sign_1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 1 1)) (>= (- (* 3 a a) (* 6 a) 1) 0))) (check-sat)
; clump_1_2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 1 1)) (= (* b b) 2) (> b 0) (>= (+ 1 a) (* b (+ 1 (* 2 a)))))) (check-sat)
; clump_1_100
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 1 1)) (= (* b b) 100) (> b 0) (>= (+ 1 a) (* b (+ 1 (* 100 a)))))) (check-sat)
; speed_sign_2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 2 1)) (>= (- (* 3 a a) (* 6 a) 1) 0))) (check-sat)
; clump_2_2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 2 1)) (= (* b b) 2) (> b 0) (>= (+ 1 a) (* b (+ 1 (* 2 a)))))) (check-sat)
; clump_2_100
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 2 1)) (= (* b b) 100) (> b 0) (>= (+ 1 a) (* b (+ 1 (* 100 a)))))) (check-sat)
; speed_sign_3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 3 1)) (<= (- (* 3 a a) (* 6 a) 1) 0))) (check-sat)
; clump_3_2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 3 1)) (= (* b b) 2) (> b 0) (>= (+ 1 a) (* b (+ 1 (* 2 a)))))) (check-sat)
; clump_3_100
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 3 1)) (= (* b b) 100) (> b 0) (>= (+ 1 a) (* b (+ 1 (* 100 a)))))) (check-sat)
; speed_sign_10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 10 1)) (<= (- (* 3 a a) (* 6 a) 1) 0))) (check-sat)
; clump_10_2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 10 1)) (= (* b b) 2) (> b 0) (>= (+ 1 a) (* b (+ 1 (* 2 a)))))) (check-sat)
; clump_10_100
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 10 1)) (= (* b b) 100) (> b 0) (>= (+ 1 a) (* b (+ 1 (* 100 a)))))) (check-sat)
; speed_sign_100
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 100 1)) (<= (- (* 3 a a) (* 6 a) 1) 0))) (check-sat)
; clump_100_2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 100 1)) (= (* b b) 2) (> b 0) (>= (+ 1 a) (* b (+ 1 (* 2 a)))))) (check-sat)
; clump_100_100
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 100 1)) (= (* b b) 100) (> b 0) (>= (+ 1 a) (* b (+ 1 (* 100 a)))))) (check-sat)
; parity_44_-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 456) (or (<= a 455) (>= a 545)))) (check-sat)
; parity_44_1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 544) (or (<= a 455) (>= a 545)))) (check-sat)
; parity_45_-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 455) (and (< 455 a) (< a 545)))) (check-sat)
; parity_45_1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 545) (and (< 455 a) (< a 545)))) (check-sat)
