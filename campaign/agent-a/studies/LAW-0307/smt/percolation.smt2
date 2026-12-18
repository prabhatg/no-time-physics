; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (let ((?x53 (* y y)))
 (let ((?x54 (* x x)))
 (let ((?x105 (+ ?x54 ?x53)))
 (> ?x105 0.0)))))
(assert
 (let ((?x53 (* y y)))
 (let ((?x88 (+ (^ (- 1.0 x) 2.0) ?x53)))
 (> ?x88 0.0))))
(assert
 (let ((?x53 (* y y)))
(let ((?x54 (* x x)))
(let ((?x105 (+ ?x54 ?x53)))
(= (* ?x105 (^ (+ (^ (- 1.0 x) 2.0) ?x53) 3.0)) 0.0)))))
(check-sat)
