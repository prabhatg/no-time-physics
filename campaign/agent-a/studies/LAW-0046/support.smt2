; LAW-0046. Real conditional means a,b. Each pair has independent local
; states given fair binary controls. Group-specific bits are independent.
(set-logic QF_NRA)
(declare-const a Real)
(declare-const b Real)
(define-fun separate ((x Real) (y Real)) Real
  (/ (+ (* x x) (* x y) (* y x) (* y y)) 4))
(define-fun paired ((x Real) (y Real)) Real
  (/ (+ (* x x) (* y y)) 2))
(define-fun excess ((x Real) (y Real)) Real
  (- (paired x y) (separate x y)))
; 1. Applies also to irrational sector recovery probabilities.
(push)
(assert (distinct (excess a b) (/ (* (- a b) (- a b)) 4)))
(check-sat)
(pop)
; 2. Readout and controls. h is the D probability and j the D,W+ probability.
(define-fun h () Real (/ 3 40))
(define-fun score ((j Real)) Real (- (* 64 j) (* 10 h)))
(define-fun keep () Real (score (/ 6 1280)))
(define-fun replace () Real (score (/ h 4)))
(push)
(assert (or (distinct keep (- (/ 9 20))) (distinct replace (/ 9 20))
            (distinct (separate keep replace) 0)
            (distinct (paired keep replace) (/ 81 400))
            (distinct (separate 1 (/ 1 4)) (/ 25 64))
            (distinct (paired 1 (/ 1 4)) (/ 17 32))))
(check-sat)
(pop)
; s,d are source and bank probabilities. Remaining weight is independent.
; u,v are indicators of matching by source and bank, respectively.
(declare-const s Real)
(declare-const d Real)
(declare-const p Real)
(declare-const q Real)
(define-fun mixture ((x Real) (y Real)) Bool
  (and (<= 0 x) (<= 0 y) (<= (+ x y) 1)))
(assert (and (mixture s d) (mixture p q)))
(define-fun joint ((x Real) (y Real) (u Bool) (v Bool)) Real
  (+ (* (- 1 x y) (separate a b))
     (* x (ite u (paired a b) (separate a b)))
     (* y (ite v (paired a b) (separate a b)))))
(define-fun agree ((u Bool) (v Bool)) Bool
  (= (joint s d u v) (joint p q u v)))
; 3. Straight pairs identify exactly the combined common weight.
(push)
(assert (distinct a b))
(assert (xor (agree true true) (= (+ s d) (+ p q))))
(check-sat)
(pop)
; 4. Pure source and pure bank can agree before crossing but separate after.
(push)
(assert (and (= a keep) (= b replace) (= s 1) (= d 0) (= p 0) (= q 1)
             (agree true true) (not (agree true false)) (not (agree false true))))
(check-sat)
(pop)
; 5. With nonzero contrast, cross-group moments identify both weights.
(push)
(assert (distinct a b))
(assert (and (agree true false) (agree false true)))
(assert (or (distinct s p) (distinct d q)))
(check-sat)
(pop)
; 6. At zero contrast these same groups cannot identify the weights.
(push)
(assert (and (= a b) (= s 1) (= q 1)
             (agree true true) (agree true false) (agree false true)))
(check-sat)
(pop)
; 7. A bank with access to a pre-shared table keyed by source can
; match the source-only law for every grouping despite nonzero contrast.
(declare-const u Bool)
(declare-const v Bool)
(push)
(assert (distinct a b))
(assert (distinct (joint 1 0 u v) (joint 0 1 u u)))
(check-sat)
(pop)
