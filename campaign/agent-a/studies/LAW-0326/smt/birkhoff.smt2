; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun k () Real)
(declare-fun q () Real)
(declare-fun p () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (let ((?x102 (- (- (+ (- b a) p) q) (/ (* k (- (^ b 3.0) (^ a 3.0))) 3.0))))
 (= (- d c) ?x102)))
(assert
 (and (distinct (- (+ (- b d) p) (/ (* k (^ b 3.0)) 3.0)) (- (+ (- a c) q) (/ (* k (^ a 3.0)) 3.0))) true))
(check-sat)
