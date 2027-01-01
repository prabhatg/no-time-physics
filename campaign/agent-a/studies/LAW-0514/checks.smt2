; idler
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (- a b) 1) (> a 1) (<= b 0))) (check-sat)
; pump
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (> a 0) (distinct (* b a (/ c a)) (* b c)))) (check-sat)
; xi
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 1) (> b 1) (= (+ a (* (- 1 a) c)) b) (= (+ a (* (- 1 a) c c)) (* b b)))) (check-sat)
; zero-point
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (- (+ a c) (+ b c)) (- a b)))) (check-sat)
; martingale-cost
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (+ b c)) (> b 0) (> c 0) (<= a b))) (check-sat)
; color-shift
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (distinct (* 440 5 (+ 1 a)) (* 550 4 (+ 1 a))))) (check-sat)
; evolution
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 1) (= b (- 1)) (= (+ a b) 0))) (check-sat)
; noise
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 0.01) (= b 0.14) (>= c 1) (<= (+ (* a a) (/ (* b b) c)) (* 0.0082 0.0082)))) (check-sat)
; eta
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= (* a b) 1) (> a 1) (> b 0) (>= b 1))) (check-sat)
; passive
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (>= b 0) (= (+ a b) 1) (> a 1))) (check-sat)
; envelope
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a c) (>= b c) (>= d 0) (<= d 1) (>= e 0) (< (* e (+ (* d a) (* (- 1 d) b))) (* e c)))) (check-sat)
; negative-slice
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (- 1)) (= b 1) (= c 0) (< (* a b) (* a c)))) (check-sat)
; wrong-endpoint
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 0) (= b 1) (= c 1) (= d 1) (< (+ (* d a) (* (- 1 d) b)) c))) (check-sat)
; dark-vacuum
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 1) (= b 0) (= c 0) (= (+ (* a b) c) 0))) (check-sat)
; passband-23
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 23)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-24
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 24)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-25
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 25)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-26
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 26)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-27
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 27)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-28
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 28)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-29
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 29)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-30
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 30)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-31
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 31)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-32
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 32)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-33
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 33)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-34
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 34)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-35
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 35)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-36
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 36)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-37
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 37)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-38
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 38)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-39
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 39)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-40
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 40)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-41
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 41)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-42
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 42)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-43
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 43)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-44
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 44)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-45
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 45)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-46
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 46)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-47
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 47)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-48
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 48)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-49
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 49)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-50
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 50)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-51
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 51)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-52
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 52)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-53
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 53)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-54
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 54)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-55
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 55)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-56
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 56)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-57
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 57)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-58
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 58)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-59
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 59)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-60
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 60)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-61
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 61)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-62
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 62)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-63
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 63)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-64
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 64)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-65
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 65)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-66
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 66)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-67
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 67)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-68
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 68)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-69
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 69)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-70
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 70)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-71
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 71)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-72
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 72)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-73
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 73)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-74
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 74)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-75
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 75)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-76
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 76)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-77
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 77)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-78
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 78)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-79
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 79)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-80
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 80)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-81
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 81)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-82
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 82)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-83
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 83)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-84
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 84)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-85
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 85)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-86
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 86)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-87
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 87)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-88
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 88)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-89
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 89)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-90
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 90)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-91
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 91)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-92
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 92)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-93
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 93)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-94
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 94)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-95
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 95)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-96
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 96)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-97
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 97)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-98
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 98)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-99
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 99)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-100
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 100)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-101
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 101)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-102
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 102)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-103
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 103)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-104
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 104)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-105
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 105)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-106
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 106)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-107
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 107)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-108
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 108)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-109
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 109)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-110
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 110)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-111
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 111)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-112
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 112)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-113
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 113)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-114
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 114)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-115
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 115)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-116
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 116)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-117
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 117)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-118
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 118)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-119
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 119)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-120
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 120)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-121
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 121)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-122
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 122)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-123
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 123)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-124
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 124)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-125
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 125)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-126
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 126)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-127
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 127)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-128
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 128)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-129
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 129)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-130
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 130)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-131
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 131)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-132
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 132)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-133
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 133)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-134
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 134)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-135
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 135)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-136
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 136)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-137
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 137)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-138
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 138)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-139
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 139)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-140
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 140)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-141
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 141)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-142
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 142)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-143
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 143)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-144
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 144)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-145
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 145)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-146
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 146)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-147
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 147)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-148
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 148)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-149
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 149)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-150
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 150)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-151
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 151)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-152
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 152)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-153
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 153)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-154
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 154)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-155
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 155)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-156
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 156)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-157
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 157)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-158
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 158)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-159
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 159)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-160
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 160)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-161
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 161)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-162
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 162)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-163
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 163)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-164
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 164)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-165
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 165)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-166
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 166)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-167
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 167)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-168
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 168)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-169
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 169)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-170
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 170)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-171
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 171)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-172
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 172)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-173
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 173)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-174
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 174)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-175
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 175)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-176
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 176)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-177
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 177)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-178
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 178)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-179
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 179)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-180
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 180)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-181
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 181)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-182
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 182)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-183
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 183)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-184
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 184)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-185
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 185)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-186
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 186)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-187
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 187)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-188
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 188)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-189
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 189)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-190
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 190)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-191
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 191)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-192
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 192)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-193
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 193)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-194
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 194)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-195
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 195)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-196
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 196)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-197
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 197)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-198
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 198)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-199
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 199)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-200
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 200)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-201
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 201)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-202
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 202)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-203
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 203)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-204
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 204)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-205
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 205)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-206
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 206)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-207
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 207)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-208
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 208)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-209
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 209)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-210
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 210)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-211
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 211)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-212
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 212)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-213
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 213)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-214
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 214)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-215
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 215)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-216
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 216)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-217
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 217)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-218
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 218)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-219
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 219)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-220
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 220)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-221
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 221)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-222
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 222)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-223
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 223)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-224
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 224)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-225
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 225)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-226
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 226)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-227
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 227)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-228
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 228)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-229
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 229)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-230
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 230)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-231
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 231)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-232
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 232)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-233
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 233)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-234
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 234)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-235
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 235)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-236
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 236)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-237
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 237)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-238
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 238)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-239
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 239)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-240
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 240)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-241
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 241)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-242
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 242)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-243
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 243)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-244
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 244)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-245
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 245)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-246
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 246)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-247
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 247)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-248
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 248)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-249
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 249)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-250
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 250)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-251
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 251)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-252
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 252)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-253
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 253)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-254
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 254)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-255
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 255)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-256
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 256)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-257
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 257)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-258
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 258)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-259
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 259)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-260
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 260)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-261
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 261)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-262
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 262)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-263
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 263)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-264
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 264)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-265
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 265)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-266
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 266)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-267
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 267)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-268
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 268)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-269
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 269)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-270
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 270)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-271
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 271)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-272
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 272)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-273
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 273)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-274
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 274)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-275
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 275)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-276
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 276)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-277
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 277)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-278
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 278)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-279
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 279)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-280
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 280)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-281
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 281)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-282
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 282)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-283
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 283)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-284
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 284)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-285
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 285)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-286
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 286)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-287
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 287)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-288
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 288)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-289
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 289)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-290
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 290)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-291
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 291)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-292
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 292)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-293
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 293)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-294
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 294)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-295
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 295)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-296
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 296)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-297
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 297)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-298
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 298)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-299
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 299)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-300
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 300)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-301
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 301)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-302
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 302)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-303
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 303)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-304
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 304)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-305
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 305)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-306
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 306)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-307
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 307)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-308
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 308)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-309
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 309)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-310
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 310)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-311
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 311)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-312
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 312)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-313
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 313)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-314
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 314)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-315
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 315)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-316
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 316)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-317
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 317)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-318
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 318)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-319
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 319)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-320
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 320)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-321
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 321)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-322
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 322)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-323
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 323)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-324
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 324)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-325
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 325)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-326
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 326)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-327
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 327)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-328
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 328)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-329
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 329)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-330
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 330)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-331
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 331)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-332
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 332)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-333
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 333)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-334
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 334)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-335
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 335)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-336
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 336)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-337
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 337)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-338
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 338)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-339
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 339)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-340
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 340)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-341
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 341)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-342
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 342)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-343
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 343)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-344
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 344)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-345
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 345)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-346
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 346)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-347
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 347)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-348
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 348)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-349
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 349)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-350
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 350)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-351
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 351)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-352
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 352)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-353
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 353)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-354
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 354)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-355
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 355)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-356
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 356)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-357
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 357)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-358
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 358)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-359
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 359)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-360
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 360)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-361
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 361)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-362
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 362)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-363
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 363)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-364
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 364)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-365
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 365)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-366
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 366)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-367
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 367)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-368
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 368)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-369
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 369)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-370
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 370)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-371
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 371)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-372
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 372)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-373
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 373)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-374
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 374)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-375
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 375)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-376
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 376)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-377
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 377)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-378
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 378)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-379
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 379)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-380
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 380)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-381
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 381)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-382
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 382)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-383
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 383)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-384
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 384)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-385
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 385)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-386
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 386)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-387
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 387)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-388
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 388)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-389
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 389)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-390
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 390)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-391
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 391)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-392
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 392)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-393
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 393)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-394
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 394)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-395
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 395)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-396
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 396)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-397
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 397)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-398
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 398)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-399
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 399)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-400
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 400)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-401
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 401)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-402
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 402)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-403
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 403)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-404
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 404)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-405
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 405)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-406
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 406)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-407
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 407)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-408
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 408)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-409
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 409)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-410
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 410)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-411
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 411)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-412
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 412)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-413
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 413)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-414
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 414)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-415
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 415)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-416
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 416)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-417
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 417)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-418
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 418)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-419
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 419)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-420
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 420)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-421
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 421)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-422
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 422)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-423
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 423)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-424
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 424)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-425
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 425)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-426
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 426)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-427
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 427)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-428
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 428)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-429
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 429)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-430
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 430)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-431
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 431)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-432
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 432)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-433
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 433)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-434
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 434)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-435
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 435)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-436
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 436)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-437
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 437)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-438
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 438)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-439
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 439)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-440
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 440)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-441
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 441)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-442
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 442)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-443
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 443)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-444
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 444)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-445
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 445)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-446
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 446)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-447
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 447)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-448
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 448)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-449
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 449)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; passband-450
(reset) (set-option :timeout 5000) (declare-const a Int)(declare-const b Int)(declare-const c Int)(declare-const d Int)(declare-const e Int)(declare-const f Int)(declare-const g Int)(declare-const h Int)(declare-const i Int)(declare-const j Int)(assert (and (= a (+ 1000 450)) (or (< (* 440 a) 91200) (> (* 550 a) 820800)))) (check-sat)
; color-1-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 1) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-1-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 1) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-2-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 2) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-2-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 2) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-2-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 2) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-3-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 3) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-3-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 3) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-3-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 3) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-3-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 3) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-4-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 4) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-4-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 4) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-4-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 4) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-4-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 4) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-4-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 4) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-5-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 5) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-5-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 5) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-5-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 5) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-5-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 5) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-5-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 5) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-5-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 5) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-6-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 6) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-6-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 6) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-6-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 6) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-6-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 6) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-6-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 6) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-6-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 6) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-6-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 6) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-7-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 7) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-7-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 7) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-7-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 7) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-7-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 7) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-7-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 7) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-7-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 7) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-7-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 7) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-7-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 7) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-8-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 8) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-8-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 8) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-8-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 8) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-8-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 8) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-8-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 8) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-8-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 8) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-8-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 8) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-8-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 8) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-8-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 8) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-9-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 9) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-9-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 9) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-9-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 9) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-9-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 9) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-9-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 9) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-9-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 9) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-9-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 9) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-9-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 9) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-9-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 9) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-9-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 9) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-10-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 10) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-10-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 10) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-10-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 10) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-10-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 10) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-10-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 10) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-10-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 10) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-10-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 10) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-10-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 10) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-10-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 10) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-10-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 10) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-10-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 10) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-11-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 11) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-11-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 11) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-11-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 11) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-11-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 11) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-11-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 11) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-11-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 11) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-11-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 11) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-11-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 11) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-11-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 11) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-11-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 11) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-11-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 11) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-11-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 11) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-12-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 12) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-12-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 12) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-12-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 12) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-12-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 12) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-12-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 12) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-12-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 12) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-12-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 12) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-12-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 12) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-12-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 12) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-12-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 12) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-12-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 12) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-12-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 12) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-12-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 12) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-13-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 13) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-13-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 13) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-13-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 13) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-13-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 13) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-13-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 13) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-13-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 13) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-13-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 13) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-13-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 13) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-13-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 13) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-13-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 13) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-13-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 13) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-13-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 13) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-13-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 13) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-13-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 13) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-14-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 14) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-14-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 14) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-14-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 14) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-14-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 14) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-14-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 14) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-14-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 14) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-14-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 14) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-14-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 14) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-14-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 14) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-14-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 14) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-14-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 14) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-14-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 14) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-14-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 14) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-14-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 14) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-14-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 14) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-15-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 15) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-15-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 15) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-15-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 15) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-15-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 15) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-15-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 15) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-15-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 15) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-15-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 15) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-15-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 15) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-15-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 15) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-15-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 15) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-15-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 15) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-15-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 15) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-15-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 15) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-15-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 15) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-15-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 15) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-15-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 15) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-16-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 16) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-16-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 16) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-16-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 16) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-16-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 16) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-16-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 16) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-16-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 16) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-16-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 16) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-16-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 16) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-16-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 16) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-16-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 16) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-16-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 16) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-16-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 16) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-16-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 16) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-16-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 16) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-16-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 16) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-16-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 16) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-16-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 16) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-17-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 17) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-17-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 17) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-17-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 17) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-17-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 17) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-17-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 17) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-17-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 17) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-17-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 17) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-17-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 17) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-17-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 17) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-17-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 17) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-17-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 17) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-17-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 17) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-17-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 17) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-17-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 17) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-17-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 17) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-17-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 17) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-17-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 17) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-17-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 17) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-18-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 18) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-18-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 18) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-18-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 18) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-18-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 18) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-18-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 18) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-18-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 18) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-18-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 18) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-18-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 18) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-18-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 18) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-18-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 18) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-18-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 18) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-18-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 18) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-18-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 18) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-18-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 18) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-18-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 18) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-18-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 18) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-18-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 18) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-18-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 18) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-18-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 18) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-19-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 19) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-19-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 19) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-19-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 19) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-19-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 19) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-19-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 19) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-19-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 19) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-19-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 19) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-19-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 19) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-19-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 19) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-19-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 19) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-19-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 19) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-19-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 19) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-19-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 19) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-19-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 19) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-19-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 19) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-19-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 19) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-19-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 19) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-19-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 19) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-19-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 19) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-19-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 19) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-20-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 20) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-20-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 20) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-20-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 20) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-20-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 20) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-20-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 20) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-20-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 20) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-20-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 20) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-20-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 20) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-20-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 20) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-20-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 20) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-20-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 20) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-20-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 20) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-20-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 20) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-20-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 20) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-20-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 20) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-20-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 20) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-20-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 20) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-20-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 20) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-20-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 20) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-20-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 20) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-20-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 20) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-21-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-21-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-21-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-21-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-21-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-21-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-21-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-21-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-21-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-21-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-21-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-21-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-21-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-21-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-21-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-21-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-21-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-21-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-21-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-21-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-21-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-21-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-22-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-23-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-24-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-25-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-26-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-27-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-28-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (= b 28) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 28) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-29-29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (= b 29) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 28) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 29) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-30-30
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (= b 30) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 28) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 29) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-30
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 30) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-31-31
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (= b 31) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 28) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 29) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-30
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 30) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-31
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 31) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-32-32
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (= b 32) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 28) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 29) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-30
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 30) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-31
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 31) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-32
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 32) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-33-33
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (= b 33) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 28) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 29) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-30
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 30) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-31
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 31) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-32
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 32) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-33
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 33) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-34-34
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (= b 34) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 28) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 29) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-30
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 30) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-31
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 31) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-32
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 32) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-33
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 33) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-34
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 34) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-35-35
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (= b 35) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 28) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 29) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-30
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 30) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-31
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 31) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-32
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 32) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-33
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 33) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-34
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 34) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-35
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 35) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-36-36
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (= b 36) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 28) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 29) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-30
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 30) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-31
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 31) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-32
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 32) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-33
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 33) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-34
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 34) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-35
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 35) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-36
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 36) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-37-37
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (= b 37) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 28) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 29) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-30
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 30) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-31
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 31) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-32
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 32) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-33
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 33) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-34
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 34) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-35
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 35) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-36
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 36) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-37
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 37) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-38-38
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (= b 38) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 28) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 29) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-30
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 30) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-31
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 31) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-32
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 32) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-33
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 33) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-34
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 34) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-35
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 35) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-36
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 36) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-37
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 37) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-38
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 38) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-39-39
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (= b 39) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 28) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 29) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-30
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 30) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-31
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 31) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-32
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 32) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-33
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 33) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-34
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 34) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-35
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 35) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-36
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 36) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-37
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 37) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-38
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 38) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-39
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 39) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-40-40
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (= b 40) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 28) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 29) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-30
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 30) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-31
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 31) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-32
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 32) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-33
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 33) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-34
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 34) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-35
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 35) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-36
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 36) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-37
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 37) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-38
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 38) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-39
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 39) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-40
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 40) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-41-41
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (= b 41) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 28) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 29) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-30
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 30) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-31
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 31) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-32
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 32) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-33
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 33) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-34
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 34) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-35
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 35) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-36
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 36) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-37
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 37) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-38
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 38) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-39
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 39) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-40
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 40) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-41
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 41) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-42-42
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (= b 42) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 28) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 29) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-30
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 30) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-31
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 31) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-32
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 32) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-33
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 33) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-34
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 34) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-35
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 35) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-36
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 36) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-37
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 37) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-38
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 38) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-39
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 39) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-40
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 40) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-41
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 41) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-42
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 42) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-43-43
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (= b 43) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 28) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 29) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-30
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 30) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-31
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 31) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-32
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 32) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-33
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 33) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-34
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 34) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-35
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 35) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-36
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 36) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-37
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 37) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-38
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 38) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-39
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 39) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-40
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 40) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-41
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 41) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-42
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 42) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-43
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 43) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-44-44
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (= b 44) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 28) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 29) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-30
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 30) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-31
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 31) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-32
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 32) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-33
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 33) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-34
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 34) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-35
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 35) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-36
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 36) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-37
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 37) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-38
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 38) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-39
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 39) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-40
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 40) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-41
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 41) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-42
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 42) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-43
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 43) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-44
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 44) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-45-45
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (= b 45) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 28) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 29) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-30
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 30) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-31
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 31) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-32
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 32) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-33
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 33) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-34
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 34) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-35
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 35) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-36
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 36) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-37
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 37) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-38
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 38) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-39
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 39) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-40
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 40) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-41
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 41) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-42
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 42) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-43
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 43) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-44
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 44) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-45
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 45) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-46-46
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (= b 46) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 28) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 29) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-30
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 30) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-31
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 31) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-32
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 32) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-33
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 33) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-34
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 34) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-35
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 35) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-36
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 36) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-37
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 37) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-38
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 38) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-39
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 39) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-40
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 40) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-41
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 41) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-42
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 42) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-43
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 43) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-44
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 44) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-45
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 45) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-46
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 46) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-47-47
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (= b 47) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 28) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 29) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-30
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 30) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-31
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 31) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-32
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 32) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-33
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 33) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-34
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 34) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-35
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 35) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-36
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 36) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-37
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 37) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-38
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 38) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-39
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 39) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-40
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 40) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-41
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 41) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-42
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 42) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-43
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 43) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-44
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 44) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-45
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 45) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-46
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 46) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-47
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 47) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-48-48
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (= b 48) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 0) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 1) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 2) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 3) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 4) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 5) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 6) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 7) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 8) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 9) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 10) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 11) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 12) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 13) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 14) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 15) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 16) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 17) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 18) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 19) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 20) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 21) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 22) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 23) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 24) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 25) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 26) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 27) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 28) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 29) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-30
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 30) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-31
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 31) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-32
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 32) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-33
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 33) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-34
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 34) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-35
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 35) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-36
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 36) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-37
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 37) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-38
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 38) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-39
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 39) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-40
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 40) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-41
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 41) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-42
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 42) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-43
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 43) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-44
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 44) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-45
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 45) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-46
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 46) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-47
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 47) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-48
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 48) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; color-49-49
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (= b 49) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3))))) (check-sat)
; donor-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 0) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 1) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 2) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 3) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 4) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 5) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 6) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 7) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 8) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 9) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 10) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 11) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 12) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 13) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 14) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 15) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 16) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 17) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-18
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 18) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-19
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 19) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-20
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 20) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-21
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 21) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-22
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 22) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-23
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 23) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-24
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 24) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-25
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 25) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-26
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 26) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-27
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 27) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-28
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 28) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-29
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 29) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-30
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 30) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-31
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 31) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-32
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 32) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-33
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 33) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-34
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 34) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-35
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 35) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-36
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 36) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-37
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 37) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-38
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 38) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-39
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 39) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-40
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 40) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-41
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 41) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-42
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 42) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-43
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 43) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-44
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 44) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-45
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 45) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-46
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 46) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-47
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 47) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-48
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 48) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-49
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 49) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-50
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 50) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-51
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 51) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-52
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 52) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-53
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 53) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-54
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 54) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-55
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 55) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-56
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 56) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-57
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 57) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-58
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 58) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-59
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 59) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-60
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 60) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-61
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 61) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-62
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 62) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-63
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 63) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-64
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 64) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-65
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 65) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-66
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 66) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-67
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 67) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-68
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 68) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-69
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 69) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-70
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 70) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-71
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 71) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-72
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 72) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-73
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 73) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-74
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 74) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-75
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 75) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-76
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 76) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-77
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 77) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-78
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 78) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-79
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 79) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-80
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 80) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-81
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 81) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-82
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 82) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-83
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 83) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-84
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 84) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-85
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 85) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-86
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 86) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-87
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 87) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-88
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 88) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-89
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 89) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-90
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 90) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-91
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 91) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-92
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 92) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-93
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 93) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-94
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 94) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-95
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 95) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-96
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 96) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-97
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 97) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-98
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 98) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; donor-99
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a 99) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1)))) (check-sat)
; cold-to-cold
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (> a 0) (> b 0) (= c (- a b)) (= (* c c) (+ (* a a) (* b b))))) (check-sat)
; neutral
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a b) (distinct (* a c) (* c b)))) (check-sat)
; field-ratio
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (> a 0) (> b 0) (distinct (* (/ a b) (/ b a)) 1))) (check-sat)
; detected
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (= a (/ 27 20)) (= b (/ 4 5)) (distinct (+ (* b b a (- a 1)) (* b (- 1 b) a)) (/ 324 625)))) (check-sat)
; weights-06-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-06-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-06-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-06-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-06-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-06-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-06-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-06-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-06-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 1)) 0))) (check-sat)
; weights-06-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 1) (* (- 1 a) 1)) 1))) (check-sat)
; weights-06-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 1) (* (- 1 a) 1)) 1))) (check-sat)
; weights-06-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 1) (* (- 1 a) 1)) 1))) (check-sat)
; weights-06-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 1) (* (- 1 a) 1)) 1))) (check-sat)
; weights-06-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 1) (* (- 1 a) 0)) 0))) (check-sat)
; weights-06-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-06-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-06-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-06-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-10-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-10-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-10-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-10-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-10-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-10-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-10-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-10-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-10-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 1)) 0))) (check-sat)
; weights-10-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 1) (* (- 1 a) 1)) 1))) (check-sat)
; weights-10-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 1) (* (- 1 a) 1)) 1))) (check-sat)
; weights-10-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 1) (* (- 1 a) 1)) 1))) (check-sat)
; weights-10-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 1) (* (- 1 a) 1)) 1))) (check-sat)
; weights-10-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 1) (* (- 1 a) 1)) 1))) (check-sat)
; weights-10-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 1) (* (- 1 a) 0)) 0))) (check-sat)
; weights-10-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-10-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-10-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-15-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-15-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-15-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-15-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-15-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-15-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-15-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-15-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-15-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 1)) 0))) (check-sat)
; weights-15-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 1) (* (- 1 a) 1)) 1))) (check-sat)
; weights-15-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 1) (* (- 1 a) 1)) 1))) (check-sat)
; weights-15-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 1) (* (- 1 a) 1)) 1))) (check-sat)
; weights-15-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 1) (* (- 1 a) 1)) 1))) (check-sat)
; weights-15-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 1) (* (- 1 a) 1)) 1))) (check-sat)
; weights-15-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 1) (* (- 1 a) 1)) 1))) (check-sat)
; weights-15-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 1) (* (- 1 a) 1)) 1))) (check-sat)
; weights-15-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 1) (* (- 1 a) 1)) 1))) (check-sat)
; weights-15-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 1) (* (- 1 a) 0)) 0))) (check-sat)
; weights-flow-0
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-flow-1
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-flow-2
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-flow-3
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-flow-4
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-flow-5
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-flow-6
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-flow-7
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 0)) 0))) (check-sat)
; weights-flow-8
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 0) (* (- 1 a) 238)) 0))) (check-sat)
; weights-flow-9
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 238) (* (- 1 a) 238)) 238))) (check-sat)
; weights-flow-10
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 238) (* (- 1 a) 238)) 238))) (check-sat)
; weights-flow-11
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 238) (* (- 1 a) 119)) 119))) (check-sat)
; weights-flow-12
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 119) (* (- 1 a) 72)) 72))) (check-sat)
; weights-flow-13
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 72) (* (- 1 a) 53)) 53))) (check-sat)
; weights-flow-14
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 53) (* (- 1 a) 43)) 43))) (check-sat)
; weights-flow-15
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 43) (* (- 1 a) 30)) 30))) (check-sat)
; weights-flow-16
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 30) (* (- 1 a) 9)) 9))) (check-sat)
; weights-flow-17
(reset) (set-option :timeout 5000) (declare-const a Real)(declare-const b Real)(declare-const c Real)(declare-const d Real)(declare-const e Real)(declare-const f Real)(declare-const g Real)(declare-const h Real)(declare-const i Real)(declare-const j Real)(assert (and (>= a 0) (<= a 1) (< (+ (* a 9) (* (- 1 a) 0)) 0))) (check-sat)
