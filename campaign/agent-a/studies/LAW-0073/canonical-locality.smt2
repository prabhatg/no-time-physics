(set-logic QF_NRA)
(declare-const s Real)
(declare-const a Real)
(declare-const b Real)
(declare-const c Real)
(declare-const q Real)
(declare-const p Real)
(declare-const z Real)
(declare-const v Real)
(declare-const defect Real)

; The perturbation preserves the constant and first odd inertia moments.
(push)
(assert (or (distinct (+ (* 3 s) (* -8 s) (* 5 s)) 0)
            (distinct (+ (* 27 s) (* -32 s) (* 5 s)) 0)))
(check-sat)
(pop)

; The signed port carries the work predicted by the midpoint action.
(push)
(assert (= q (- (* 2 z v) p)))
(assert (distinct (- (* q q) (* p p)) (* 2 z v (- q p))))
(check-sat)
(pop)

; A single exact three-node block from a unit left kick produces a far tail.
(push)
(assert (= (- (* 5 a) b) 4))
(assert (= (+ (- a) (* 6 b) (- c)) 0))
(assert (= (- (* 5 c) b) 0))
(assert (distinct (* 35 c) 1))
(check-sat)
(pop)

; The local energy rotation changes an adjacent spectator bracket.
(push)
(assert (= defect (+ (* 2 0) (* 1 1) (* 2 0))))
(assert (= defect 0))
(check-sat)
(pop)

; Kick-drift-kick preserves a canonical split and changes physical energy
; for the concrete unit kick: initial 1/2, final (1/4+1/4+1)/2.
(push)
(assert (= (/ 1 2) (/ (+ (/ 1 4) (/ 1 4) 1) 2)))
(check-sat)
(pop)
