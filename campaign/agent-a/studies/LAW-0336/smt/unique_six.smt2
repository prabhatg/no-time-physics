; benchmark generated from python API
(set-info :status unknown)
(declare-fun f () Real)
(declare-fun e () Real)
(declare-fun d () Real)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (let ((?x33 (* (/ 63.0 256.0) f)))
 (let ((?x39 (* (/ 35.0 128.0) e)))
 (let ((?x85 (* (/ 5.0 16.0) d)))
 (let ((?x148 (+ (+ (+ (+ 0.0 (* 1.0 a)) (* (/ 1.0 2.0) b)) (* (/ 3.0 8.0) c)) ?x85)))
 (= (+ (+ ?x148 ?x39) ?x33) 0.0))))))
(assert
 (let ((?x153 (+ (+ (+ (+ 0.0 (* 1.0 a)) (* 1.0 b)) (* 1.0 c)) (* 1.0 d))))
 (= (+ (+ ?x153 (* 1.0 e)) (* 1.0 f)) 0.0)))
(assert
 (let ((?x40 (* (/ 693.0 256.0) f)))
 (let ((?x102 (* (/ 315.0 128.0) e)))
 (let ((?x166 (* (/ 35.0 16.0) d)))
 (let ((?x26 (+ (+ (+ (+ 0.0 (* 1.0 a)) (* (/ 3.0 2.0) b)) (* (/ 15.0 8.0) c)) ?x166)))
 (= (+ (+ ?x26 ?x102) ?x40) 0.0))))))
(assert
 (let ((?x142 (* 6.0 f)))
 (let ((?x152 (* 5.0 e)))
 (let ((?x37 (* 4.0 d)))
 (let ((?x151 (+ (+ (+ (+ 0.0 (* 1.0 a)) (* 2.0 b)) (* 3.0 c)) ?x37)))
 (= (+ (+ ?x151 ?x152) ?x142) 0.0))))))
(assert
 (let ((?x62 (* (/ 3043.0 640.0) f)))
 (let ((?x61 (* (/ 31.0 8.0) e)))
 (let ((?x139 (* (/ 71.0 24.0) d)))
 (let ((?x146 (+ (+ (+ (+ 0.0 (* 0.0 a)) (* 1.0 b)) (* 2.0 c)) ?x139)))
 (= (* 3.0 (+ (+ ?x146 ?x61) ?x62)) (- 2.0)))))))
(assert
 (let ((?x89 (* (/ 87.0 10.0) f)))
 (let ((?x117 (* (/ 77.0 12.0) e)))
 (let ((?x71 (* (/ 13.0 3.0) d)))
 (let ((?x63 (+ (+ (+ (+ 0.0 (* 0.0 a)) (* 1.0 b)) (* (/ 5.0 2.0) c)) ?x71)))
 (= (+ (+ ?x63 ?x117) ?x89) 0.0))))))
(assert
 (or (and (distinct a 16.0) true) (and (distinct b (- 344.0)) true) (and (distinct c 1536.0) true) (and (distinct d (- 2744.0)) true) (and (distinct e 2176.0) true) (and (distinct f (- 640.0)) true)))
(check-sat)
