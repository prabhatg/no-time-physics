; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun d () Real)
(declare-fun s () Real)
(assert
 (> x 0.0))
(assert
 (= (- (/ 9.0 16.0)) d))
(assert
 (= (- (/ 1.0 16.0)) s))
(assert
 (= (* x (^ (- d (* 9.0 s)) 2.0)) 1.0))
(check-sat)
