; benchmark generated from python API
(set-info :status unknown)
(declare-fun v5 () Real)
(declare-fun v4 () Real)
(declare-fun v3 () Real)
(declare-fun v2 () Real)
(declare-fun v1 () Real)
(declare-fun u5 () Real)
(declare-fun u4 () Real)
(declare-fun u3 () Real)
(declare-fun u2 () Real)
(declare-fun u1 () Real)
(assert
 (let ((?x60 (* v1 1.0)))
 (let ((?x110 (+ ?x60 (* v2 (/ 1.0 4.0)) (* v3 (/ 1.0 9.0)) (* v4 (/ 1.0 16.0)) (* v5 (/ 1.0 25.0)))))
 (let ((?x86 (* u1 1.0)))
 (let ((?x83 (+ ?x86 (* u2 (/ 1.0 4.0)) (* u3 (/ 1.0 9.0)) (* u4 (/ 1.0 16.0)) (* u5 (/ 1.0 25.0)))))
 (= ?x83 ?x110))))))
(assert
 (let ((?x60 (* v1 1.0)))
 (let ((?x100 (+ ?x60 (* v2 (/ 1.0 2.0)) (* v3 (/ 1.0 3.0)) (* v4 (/ 1.0 4.0)) (* v5 (/ 1.0 5.0)))))
 (let ((?x86 (* u1 1.0)))
 (let ((?x154 (+ ?x86 (* u2 (/ 1.0 2.0)) (* u3 (/ 1.0 3.0)) (* u4 (/ 1.0 4.0)) (* u5 (/ 1.0 5.0)))))
 (= ?x154 ?x100))))))
(assert
 (let ((?x60 (* v1 1.0)))
 (let ((?x135 (+ ?x60 (* v2 1.0) (* v3 1.0) (* v4 1.0) (* v5 1.0))))
 (let ((?x86 (* u1 1.0)))
 (let ((?x140 (+ ?x86 (* u2 1.0) (* u3 1.0) (* u4 1.0) (* u5 1.0))))
 (= ?x140 ?x135))))))
(assert
 (let ((?x60 (* v1 1.0)))
 (let ((?x87 (+ ?x60 (* v2 2.0) (* v3 3.0) (* v4 4.0) (* v5 5.0))))
 (let ((?x86 (* u1 1.0)))
 (let ((?x80 (+ ?x86 (* u2 2.0) (* u3 3.0) (* u4 4.0) (* u5 5.0))))
 (= ?x80 ?x87))))))
(assert
 (= (* u1 80.0) 1.0))
(assert
 (= (* u2 80.0) 0.0))
(assert
 (= (* u3 80.0) 54.0))
(assert
 (= (* u4 80.0) 0.0))
(assert
 (= (* u5 80.0) 25.0))
(assert
 (= (* v1 80.0) 0.0))
(assert
 (= (* v2 80.0) 16.0))
(assert
 (= (* v3 80.0) 0.0))
(assert
 (= (* v4 80.0) 64.0))
(assert
 (= (* v5 80.0) 0.0))
(assert
 (= (/ 2.0 5.0) (+ (* u1 4.0) (* u3 (/ 4.0 9.0)) (* u5 (/ 4.0 25.0)))))
(check-sat)
