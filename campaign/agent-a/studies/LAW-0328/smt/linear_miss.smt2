; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (let ((?x42 (* (* a b) u)))
 (> ?x42 0.0)))
(assert
 (= (/ (- (+ (+ x y) x) y) 2.0) (+ x (* (* a b) u))))
(check-sat)
