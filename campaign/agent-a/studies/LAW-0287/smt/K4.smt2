; benchmark generated from python API
(set-info :status unknown)
(declare-fun pos () Int)
(declare-fun lower () Int)
(declare-fun left () Int)
(declare-fun neg () Int)
(declare-fun right () Int)
(declare-fun upper () Int)
(assert
 (= (+ lower pos) 0))
(assert
 (= (+ left pos) 0))
(assert
 (= (- (- lower) neg) 0))
(assert
 (= (+ right neg) 0))
(assert
 (= (+ upper neg) 0))
(assert
 (= (- (- left) neg) 0))
(assert
 (= (- (- upper) pos) 0))
(assert
 (= (- (- right) pos) 0))
(assert
 (= lower 1))
(check-sat)
