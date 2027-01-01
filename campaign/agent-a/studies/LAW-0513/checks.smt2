; gain
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (> a (- 1)) (>= (* b (+ a 3)) (* 1.5 a a)) (< b (- (* 0.42 a a) (* 0.06 a a a))))) (check-sat)
; young
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (> (* 30 a b) (+ (* 9 a a) (* 25 b b))))) (check-sat)
; scatter
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (<= a (* 2 b)) (>= c (- (* 0.42 b) (* 0.06 a))) (<= (* 30 d) (+ (* 9 b) (* 25 e))) (> (* 6 (- d c)) (* 5 e)))) (check-sat)
; bound
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0.078) (<= a (* 5.0 b)) (<= (* 6 b) 0.0065))) (check-sat)
; interval
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (- (^ (+ a b) 2) (^ (- a b) 2)) (* 4 a b)))) (check-sat)
; speed
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 3) (= (* b a) 1) (distinct (* 3 b) 1))) (check-sat)
; curvature
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (> a 0) (> b 0) (= (* 3 a b) 1) (= c (* 3 a)) (distinct (* c b) 1))) (check-sat)
; common-shift
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (+ a c) (+ b c)) (distinct a b))) (check-sat)
; free-shift
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 0.0851427) (= b 0) (= c 0.0851427) (= (+ b c) a))) (check-sat)
; covariance
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a (- 1)) (<= a 1) (> (- (+ (* 120 120) (* 75 75)) (* 2 120 75 a)) (* 195 195)))) (check-sat)
; primary
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* 2975 a a) 12996000) (> a 0) (or (<= a 66) (>= a 67)))) (check-sat)
; six-dust
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 0.02237) (= b 0.12) (= b (* 5 a)))) (check-sat)
; sbf
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a b) (>= b 0) (= (* c c (+ 1 a)) (+ 1 b)) (> c 1))) (check-sat)
; maser
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 1) (= b 1.04375) (= a b))) (check-sat)
; angular-escape
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 0.00001) (= b 0.9245) (= (+ (* (- 1 a) b) (* a c)) 1) (> c 7500))) (check-sat)
; diamond-0-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 0) (= d 0) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-0-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 0) (= d 1) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-0-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 0) (= d 2) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-0-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 0) (= d 3) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-0-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 0) (= d 4) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-0-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 0) (= d 5) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-0-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 0) (= d 6) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-1-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 1) (= d 0) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-1-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 1) (= d 1) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-1-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 1) (= d 2) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-1-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 1) (= d 3) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-1-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 1) (= d 4) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-1-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 1) (= d 5) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-1-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 1) (= d 6) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-2-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 2) (= d 0) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-2-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 2) (= d 1) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-2-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 2) (= d 2) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-2-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 2) (= d 3) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-2-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 2) (= d 4) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-2-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 2) (= d 5) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-2-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 2) (= d 6) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-3-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 3) (= d 0) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-3-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 3) (= d 1) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-3-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 3) (= d 2) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-3-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 3) (= d 3) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-3-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 3) (= d 4) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-3-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 3) (= d 5) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-3-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 3) (= d 6) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-4-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 4) (= d 0) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-4-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 4) (= d 1) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-4-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 4) (= d 2) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-4-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 4) (= d 3) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-4-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 4) (= d 4) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-4-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 4) (= d 5) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-4-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 4) (= d 6) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-5-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 5) (= d 0) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-5-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 5) (= d 1) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-5-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 5) (= d 2) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-5-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 5) (= d 3) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-5-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 5) (= d 4) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-5-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 5) (= d 5) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-5-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 5) (= d 6) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-6-0
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 6) (= d 0) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-6-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 6) (= d 1) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-6-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 6) (= d 2) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-6-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 6) (= d 3) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-6-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 6) (= d 4) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-6-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 6) (= d 5) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; diamond-6-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= c 6) (= d 6) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d)))) (check-sat)
; fluctuation-1-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 2) 2) (> a 1))) (check-sat)
; fluctuation-1-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 4) 3) (> a 1))) (check-sat)
; fluctuation-1-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 6) 4) (> a 1))) (check-sat)
; fluctuation-1-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 8) 5) (> a 1))) (check-sat)
; fluctuation-1-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 10) 6) (> a 1))) (check-sat)
; fluctuation-1-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 12) 7) (> a 1))) (check-sat)
; fluctuation-1-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 14) 8) (> a 1))) (check-sat)
; fluctuation-1-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 16) 9) (> a 1))) (check-sat)
; fluctuation-1-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 18) 10) (> a 1))) (check-sat)
; fluctuation-1-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 20) 11) (> a 1))) (check-sat)
; fluctuation-1-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 22) 12) (> a 1))) (check-sat)
; fluctuation-1-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 24) 13) (> a 1))) (check-sat)
; fluctuation-1-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 26) 14) (> a 1))) (check-sat)
; fluctuation-1-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 28) 15) (> a 1))) (check-sat)
; fluctuation-1-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 30) 16) (> a 1))) (check-sat)
; fluctuation-1-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 32) 17) (> a 1))) (check-sat)
; fluctuation-2-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 3) 3) (> a 1))) (check-sat)
; fluctuation-2-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 6) 5) (> a 1))) (check-sat)
; fluctuation-2-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 9) 7) (> a 1))) (check-sat)
; fluctuation-2-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 12) 9) (> a 1))) (check-sat)
; fluctuation-2-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 15) 11) (> a 1))) (check-sat)
; fluctuation-2-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 18) 13) (> a 1))) (check-sat)
; fluctuation-2-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 21) 15) (> a 1))) (check-sat)
; fluctuation-2-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 24) 17) (> a 1))) (check-sat)
; fluctuation-2-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 27) 19) (> a 1))) (check-sat)
; fluctuation-2-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 30) 21) (> a 1))) (check-sat)
; fluctuation-2-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 33) 23) (> a 1))) (check-sat)
; fluctuation-2-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 36) 25) (> a 1))) (check-sat)
; fluctuation-2-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 39) 27) (> a 1))) (check-sat)
; fluctuation-2-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 42) 29) (> a 1))) (check-sat)
; fluctuation-2-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 45) 31) (> a 1))) (check-sat)
; fluctuation-2-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 48) 33) (> a 1))) (check-sat)
; fluctuation-3-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 4) 4) (> a 1))) (check-sat)
; fluctuation-3-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 8) 7) (> a 1))) (check-sat)
; fluctuation-3-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 12) 10) (> a 1))) (check-sat)
; fluctuation-3-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 16) 13) (> a 1))) (check-sat)
; fluctuation-3-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 20) 16) (> a 1))) (check-sat)
; fluctuation-3-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 24) 19) (> a 1))) (check-sat)
; fluctuation-3-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 28) 22) (> a 1))) (check-sat)
; fluctuation-3-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 32) 25) (> a 1))) (check-sat)
; fluctuation-3-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 36) 28) (> a 1))) (check-sat)
; fluctuation-3-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 40) 31) (> a 1))) (check-sat)
; fluctuation-3-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 44) 34) (> a 1))) (check-sat)
; fluctuation-3-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 48) 37) (> a 1))) (check-sat)
; fluctuation-3-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 52) 40) (> a 1))) (check-sat)
; fluctuation-3-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 56) 43) (> a 1))) (check-sat)
; fluctuation-3-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 60) 46) (> a 1))) (check-sat)
; fluctuation-3-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 64) 49) (> a 1))) (check-sat)
; fluctuation-4-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 5) 5) (> a 1))) (check-sat)
; fluctuation-4-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 10) 9) (> a 1))) (check-sat)
; fluctuation-4-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 15) 13) (> a 1))) (check-sat)
; fluctuation-4-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 20) 17) (> a 1))) (check-sat)
; fluctuation-4-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 25) 21) (> a 1))) (check-sat)
; fluctuation-4-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 30) 25) (> a 1))) (check-sat)
; fluctuation-4-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 35) 29) (> a 1))) (check-sat)
; fluctuation-4-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 40) 33) (> a 1))) (check-sat)
; fluctuation-4-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 45) 37) (> a 1))) (check-sat)
; fluctuation-4-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 50) 41) (> a 1))) (check-sat)
; fluctuation-4-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 55) 45) (> a 1))) (check-sat)
; fluctuation-4-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 60) 49) (> a 1))) (check-sat)
; fluctuation-4-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 65) 53) (> a 1))) (check-sat)
; fluctuation-4-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 70) 57) (> a 1))) (check-sat)
; fluctuation-4-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 75) 61) (> a 1))) (check-sat)
; fluctuation-4-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 80) 65) (> a 1))) (check-sat)
; fluctuation-5-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 6) 6) (> a 1))) (check-sat)
; fluctuation-5-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 12) 11) (> a 1))) (check-sat)
; fluctuation-5-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 18) 16) (> a 1))) (check-sat)
; fluctuation-5-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 24) 21) (> a 1))) (check-sat)
; fluctuation-5-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 30) 26) (> a 1))) (check-sat)
; fluctuation-5-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 36) 31) (> a 1))) (check-sat)
; fluctuation-5-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 42) 36) (> a 1))) (check-sat)
; fluctuation-5-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 48) 41) (> a 1))) (check-sat)
; fluctuation-5-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 54) 46) (> a 1))) (check-sat)
; fluctuation-5-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 60) 51) (> a 1))) (check-sat)
; fluctuation-5-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 66) 56) (> a 1))) (check-sat)
; fluctuation-5-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 72) 61) (> a 1))) (check-sat)
; fluctuation-5-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 78) 66) (> a 1))) (check-sat)
; fluctuation-5-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 84) 71) (> a 1))) (check-sat)
; fluctuation-5-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 90) 76) (> a 1))) (check-sat)
; fluctuation-5-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 96) 81) (> a 1))) (check-sat)
; fluctuation-6-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 7) 7) (> a 1))) (check-sat)
; fluctuation-6-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 14) 13) (> a 1))) (check-sat)
; fluctuation-6-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 21) 19) (> a 1))) (check-sat)
; fluctuation-6-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 28) 25) (> a 1))) (check-sat)
; fluctuation-6-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 35) 31) (> a 1))) (check-sat)
; fluctuation-6-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 42) 37) (> a 1))) (check-sat)
; fluctuation-6-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 49) 43) (> a 1))) (check-sat)
; fluctuation-6-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 56) 49) (> a 1))) (check-sat)
; fluctuation-6-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 63) 55) (> a 1))) (check-sat)
; fluctuation-6-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 70) 61) (> a 1))) (check-sat)
; fluctuation-6-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 77) 67) (> a 1))) (check-sat)
; fluctuation-6-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 84) 73) (> a 1))) (check-sat)
; fluctuation-6-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 91) 79) (> a 1))) (check-sat)
; fluctuation-6-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 98) 85) (> a 1))) (check-sat)
; fluctuation-6-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 105) 91) (> a 1))) (check-sat)
; fluctuation-6-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a 112) 97) (> a 1))) (check-sat)
; chart-012mmm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) a) 2) (^ (* (- 1) b) 2) (^ (* (- 1) c) 2))))) (check-sat)
; chart-012mmp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) a) 2) (^ (* (- 1) b) 2) (^ (* 1 c) 2))))) (check-sat)
; chart-012mpm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) a) 2) (^ (* 1 b) 2) (^ (* (- 1) c) 2))))) (check-sat)
; chart-012mpp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) a) 2) (^ (* 1 b) 2) (^ (* 1 c) 2))))) (check-sat)
; chart-012pmm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 a) 2) (^ (* (- 1) b) 2) (^ (* (- 1) c) 2))))) (check-sat)
; chart-012pmp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 a) 2) (^ (* (- 1) b) 2) (^ (* 1 c) 2))))) (check-sat)
; chart-012ppm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 a) 2) (^ (* 1 b) 2) (^ (* (- 1) c) 2))))) (check-sat)
; chart-012ppp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 a) 2) (^ (* 1 b) 2) (^ (* 1 c) 2))))) (check-sat)
; chart-021mmm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) a) 2) (^ (* (- 1) c) 2) (^ (* (- 1) b) 2))))) (check-sat)
; chart-021mmp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) a) 2) (^ (* (- 1) c) 2) (^ (* 1 b) 2))))) (check-sat)
; chart-021mpm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) a) 2) (^ (* 1 c) 2) (^ (* (- 1) b) 2))))) (check-sat)
; chart-021mpp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) a) 2) (^ (* 1 c) 2) (^ (* 1 b) 2))))) (check-sat)
; chart-021pmm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 a) 2) (^ (* (- 1) c) 2) (^ (* (- 1) b) 2))))) (check-sat)
; chart-021pmp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 a) 2) (^ (* (- 1) c) 2) (^ (* 1 b) 2))))) (check-sat)
; chart-021ppm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 a) 2) (^ (* 1 c) 2) (^ (* (- 1) b) 2))))) (check-sat)
; chart-021ppp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 a) 2) (^ (* 1 c) 2) (^ (* 1 b) 2))))) (check-sat)
; chart-102mmm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) b) 2) (^ (* (- 1) a) 2) (^ (* (- 1) c) 2))))) (check-sat)
; chart-102mmp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) b) 2) (^ (* (- 1) a) 2) (^ (* 1 c) 2))))) (check-sat)
; chart-102mpm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) b) 2) (^ (* 1 a) 2) (^ (* (- 1) c) 2))))) (check-sat)
; chart-102mpp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) b) 2) (^ (* 1 a) 2) (^ (* 1 c) 2))))) (check-sat)
; chart-102pmm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 b) 2) (^ (* (- 1) a) 2) (^ (* (- 1) c) 2))))) (check-sat)
; chart-102pmp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 b) 2) (^ (* (- 1) a) 2) (^ (* 1 c) 2))))) (check-sat)
; chart-102ppm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 b) 2) (^ (* 1 a) 2) (^ (* (- 1) c) 2))))) (check-sat)
; chart-102ppp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 b) 2) (^ (* 1 a) 2) (^ (* 1 c) 2))))) (check-sat)
; chart-120mmm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) b) 2) (^ (* (- 1) c) 2) (^ (* (- 1) a) 2))))) (check-sat)
; chart-120mmp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) b) 2) (^ (* (- 1) c) 2) (^ (* 1 a) 2))))) (check-sat)
; chart-120mpm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) b) 2) (^ (* 1 c) 2) (^ (* (- 1) a) 2))))) (check-sat)
; chart-120mpp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) b) 2) (^ (* 1 c) 2) (^ (* 1 a) 2))))) (check-sat)
; chart-120pmm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 b) 2) (^ (* (- 1) c) 2) (^ (* (- 1) a) 2))))) (check-sat)
; chart-120pmp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 b) 2) (^ (* (- 1) c) 2) (^ (* 1 a) 2))))) (check-sat)
; chart-120ppm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 b) 2) (^ (* 1 c) 2) (^ (* (- 1) a) 2))))) (check-sat)
; chart-120ppp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 b) 2) (^ (* 1 c) 2) (^ (* 1 a) 2))))) (check-sat)
; chart-201mmm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) c) 2) (^ (* (- 1) a) 2) (^ (* (- 1) b) 2))))) (check-sat)
; chart-201mmp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) c) 2) (^ (* (- 1) a) 2) (^ (* 1 b) 2))))) (check-sat)
; chart-201mpm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) c) 2) (^ (* 1 a) 2) (^ (* (- 1) b) 2))))) (check-sat)
; chart-201mpp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) c) 2) (^ (* 1 a) 2) (^ (* 1 b) 2))))) (check-sat)
; chart-201pmm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 c) 2) (^ (* (- 1) a) 2) (^ (* (- 1) b) 2))))) (check-sat)
; chart-201pmp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 c) 2) (^ (* (- 1) a) 2) (^ (* 1 b) 2))))) (check-sat)
; chart-201ppm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 c) 2) (^ (* 1 a) 2) (^ (* (- 1) b) 2))))) (check-sat)
; chart-201ppp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 c) 2) (^ (* 1 a) 2) (^ (* 1 b) 2))))) (check-sat)
; chart-210mmm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) c) 2) (^ (* (- 1) b) 2) (^ (* (- 1) a) 2))))) (check-sat)
; chart-210mmp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) c) 2) (^ (* (- 1) b) 2) (^ (* 1 a) 2))))) (check-sat)
; chart-210mpm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) c) 2) (^ (* 1 b) 2) (^ (* (- 1) a) 2))))) (check-sat)
; chart-210mpp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* (- 1) c) 2) (^ (* 1 b) 2) (^ (* 1 a) 2))))) (check-sat)
; chart-210pmm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 c) 2) (^ (* (- 1) b) 2) (^ (* (- 1) a) 2))))) (check-sat)
; chart-210pmp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 c) 2) (^ (* (- 1) b) 2) (^ (* 1 a) 2))))) (check-sat)
; chart-210ppm
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 c) 2) (^ (* 1 b) 2) (^ (* (- 1) a) 2))))) (check-sat)
; chart-210ppp
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ (^ (* 1 c) 2) (^ (* 1 b) 2) (^ (* 1 a) 2))))) (check-sat)
; skew-0-0-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 0) (= b 0) (= c 6) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-0-1-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 0) (= b 1) (= c 5) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-0-2-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 0) (= b 2) (= c 4) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-0-3-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 0) (= b 3) (= c 3) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-0-4-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 0) (= b 4) (= c 2) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-0-5-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 0) (= b 5) (= c 1) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-0-6-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 0) (= b 6) (= c 0) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-1-0-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 1) (= b 0) (= c 5) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-1-1-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 1) (= b 1) (= c 4) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-1-2-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 1) (= b 2) (= c 3) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-1-3-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 1) (= b 3) (= c 2) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-1-4-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 1) (= b 4) (= c 1) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-1-5-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 1) (= b 5) (= c 0) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-2-0-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 2) (= b 0) (= c 4) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-2-1-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 2) (= b 1) (= c 3) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-2-2-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 2) (= b 2) (= c 2) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-2-3-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 2) (= b 3) (= c 1) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-2-4-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 2) (= b 4) (= c 0) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-3-0-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 3) (= b 0) (= c 3) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-3-1-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 3) (= b 1) (= c 2) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-3-2-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 3) (= b 2) (= c 1) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-3-3-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 3) (= b 3) (= c 0) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-4-0-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 4) (= b 0) (= c 2) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-4-1-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 4) (= b 1) (= c 1) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-4-2-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 4) (= b 2) (= c 0) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-5-0-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 5) (= b 0) (= c 1) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-5-1-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 5) (= b 1) (= c 0) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; skew-6-0-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 6) (= b 0) (= c 0) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2)))))) (check-sat)
; dark-1
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 1) (= b (- a 1)) (= b 5))) (check-sat)
; dark-2
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 2) (= b (- a 1)) (= b 5))) (check-sat)
; dark-3
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 3) (= b (- a 1)) (= b 5))) (check-sat)
; dark-4
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 4) (= b (- a 1)) (= b 5))) (check-sat)
; dark-5
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 5) (= b (- a 1)) (= b 5))) (check-sat)
; dark-6
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 6) (= b (- a 1)) (= b 5))) (check-sat)
; dark-7
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 7) (= b (- a 1)) (= b 5))) (check-sat)
; dark-8
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 8) (= b (- a 1)) (= b 5))) (check-sat)
; dark-9
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 9) (= b (- a 1)) (= b 5))) (check-sat)
; dark-10
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 10) (= b (- a 1)) (= b 5))) (check-sat)
; dark-11
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 11) (= b (- a 1)) (= b 5))) (check-sat)
; dark-12
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a 12) (= b (- a 1)) (= b 5))) (check-sat)
