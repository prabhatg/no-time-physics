; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun p () Real)
(declare-fun f () Real)
(declare-fun d () Real)
(assert
 (= (- (/ 1.0 10.0)) a))
(assert
 (= b a))
(assert
 (= c a))
(assert
 (= p a))
(assert
 (= f a))
(assert
 (= (- (/ 1.0 20.0)) d))
(assert
 (let ((?x28 (+ 1.0 a)))
(let ((?x32 (+ ?x28 d)))
(let ((?x23 (* ?x32 p)))
(let ((?x21 (+ ?x28 (* ?x28 b))))
(let ((?x25 (+ ?x21 d)))
(let ((?x35 (+ (+ (+ (+ ?x21 (* ?x21 c)) d) ?x23) (* (+ ?x25 ?x23) f))))
(let ((?x391 (+ (+ (+ (+ ?x21 (* ?x32 c)) d) (* ?x21 p)) (* (+ ?x25 (* ?x21 p)) f))))
(< ?x391 ?x35)))))))))
(check-sat)
