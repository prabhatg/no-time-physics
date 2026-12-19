; benchmark generated from python API
(set-info :status unknown)
(declare-fun s () Real)
(declare-fun t () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (= x (- (* 3.0 t) (* 31.0 s))))
(assert
 (= y (- (+ 1.0 t) (* 65.0 s))))
(assert
 (= z (- (- 1.0 t) (* 127.0 s))))
(assert
 (let ((?x96 (* 8.0 t)))
(let ((?x25 (* 2.0 x)))
(let ((?x26 (+ ?x25 y)))
(let ((?x27 (- ?x26 z)))
(and (distinct ?x27 ?x96) true))))))
(check-sat)
