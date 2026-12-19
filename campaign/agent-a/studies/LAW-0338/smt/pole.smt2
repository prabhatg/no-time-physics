; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun d () Real)
(declare-fun s () Real)
(assert
 (= a 9.0))
(assert
 (= (- (/ 9.0 16.0)) d))
(assert
 (= (- (/ 1.0 16.0)) s))
(assert
 (= (- d (* a s)) 0.0))
(check-sat)
