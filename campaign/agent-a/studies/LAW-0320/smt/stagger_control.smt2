; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun d () Real)
(assert
 (= a 1.0))
(assert
 (= b 1.0))
(assert
 (= (/ 1.0 4.0) d))
(assert
 (let ((?x515 (+ a b)))
 (= (- (+ (+ a d) b) d) ?x515)))
(assert
 (let ((?x267 (+ a d)))
(and (distinct ?x267 a) true)))
(check-sat)
