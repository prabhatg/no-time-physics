; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun e () Real)
(declare-fun s () Real)
(declare-fun z () Real)
(assert
 (= x (/ 3.0 5.0)))
(assert
 (= e (/ 9.0 10.0)))
(assert
 (= s (/ 4.0 5.0)))
(assert
 (let ((?x81 (* z z)))
 (= ?x81 (+ (* e e) (* s s)))))
(assert
 (> z 1.0))
(check-sat)
