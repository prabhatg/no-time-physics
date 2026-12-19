; benchmark generated from python API
(set-info :status unknown)
(declare-fun s () Real)
(declare-fun t () Real)
(declare-fun u () Real)
(declare-fun r () Real)
(assert
 (let ((?x67 (* s s)))
(let ((?x87 (* t t)))
(let ((?x70 (* r r)))
(let ((?x59 (- (+ (^ (+ (+ r s) u) 2.0) (^ (+ t s) 2.0)) ?x70)))
(and (distinct (- (- (- ?x59 ?x87) (^ (+ s u) 2.0)) ?x67) (* 2.0 (+ (+ (* r s) (* r u)) (* t s)))) true))))))
(check-sat)
