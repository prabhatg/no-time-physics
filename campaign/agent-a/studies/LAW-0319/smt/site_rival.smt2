; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (= a 1.0))
(assert
 (= b 2.0))
(assert
 (= c 1.0))
(assert
 (= d 2.0))
(assert
 (let ((?x164 (- (+ (/ (+ a c) 8.0) (/ (* 9.0 (+ b d)) 8.0)) (/ (+ (+ (+ a b) c) d) 8.0))))
(and (distinct ?x164 (/ (+ (+ (+ a b) c) d) 2.0)) true)))
(check-sat)
