; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun c () Real)
(declare-fun s () Real)
(declare-fun r () Real)
(declare-fun p () Real)
(assert
 (let ((?x48 (+ c d)))
 (let ((?x78 (- r s)))
 (= ?x78 ?x48))))
(assert
 (let ((?x78 (- r s)))
(and (distinct ?x78 (+ (+ (- c p) d) p)) true)))
(check-sat)
