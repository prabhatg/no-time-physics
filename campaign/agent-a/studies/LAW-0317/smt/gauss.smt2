; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(declare-fun dq () Int)
(declare-fun flux () Int)
(declare-fun j () Int)
(declare-fun l () Int)
(assert
 (= (- flux dq) i))
(assert
 (= (- l flux) j))
(assert
 (let ((?x56 (+ i j)))
(and (distinct ?x56 (- l dq)) true)))
(check-sat)
