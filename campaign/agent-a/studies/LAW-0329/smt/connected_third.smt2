; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun q () Real)
(declare-fun c () Real)
(declare-fun y () Real)
(declare-fun r () Real)
(declare-fun z () Real)
(declare-fun d () Real)
(assert
 (= x (+ (* a b) (* (* 2.0 p) p))))
(assert
 (= y (+ (* a c) (* (* 2.0 q) q))))
(assert
 (= z (+ (* b c) (* (* 2.0 r) r))))
(assert
 (let ((?x63 (* (* (* 8.0 p) q) r)))
 (let ((?x36 (+ (+ (* (* p p) c) (* (* q q) b)) (* (* r r) a))))
 (= d (+ (+ (* (* a b) c) (* 2.0 ?x36)) ?x63)))))
(assert
 (let ((?x63 (* (* (* 8.0 p) q) r)))
(let ((?x71 (+ (- (- (- d (* a z)) (* b y)) (* c x)) (* (* (* 2.0 a) b) c))))
(and (distinct ?x71 ?x63) true))))
(check-sat)
