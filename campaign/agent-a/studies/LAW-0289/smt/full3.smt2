; benchmark generated from python API
(set-info :status unknown)
(declare-fun f100 () Real)
(declare-fun f000 () Real)
(declare-fun f001 () Real)
(declare-fun f010 () Real)
(declare-fun f002 () Real)
(declare-fun f200 () Real)
(declare-fun f020 () Real)
(declare-fun f011 () Real)
(declare-fun f101 () Real)
(declare-fun f110 () Real)
(declare-fun f012 () Real)
(declare-fun f201 () Real)
(declare-fun f120 () Real)
(declare-fun f021 () Real)
(declare-fun f102 () Real)
(declare-fun f210 () Real)
(declare-fun f022 () Real)
(declare-fun f202 () Real)
(declare-fun f220 () Real)
(declare-fun f111 () Real)
(declare-fun f112 () Real)
(declare-fun f211 () Real)
(declare-fun f121 () Real)
(declare-fun f122 () Real)
(declare-fun f212 () Real)
(declare-fun f221 () Real)
(declare-fun f222 () Real)
(assert
 (= f100 1.0))
(assert
 (let ((?x341 (+ f000 f000)))
 (= ?x341 0.0)))
(assert
 (= (+ (+ f000 f000) f000) 0.0))
(assert
 (= (+ f001 f000) 0.0))
(assert
 (= (+ (+ f001 f010) f100) 0.0))
(assert
 (= (+ f002 f000) 0.0))
(assert
 (= (+ (+ f002 f020) f200) 0.0))
(assert
 (= (+ f010 f020) 0.0))
(assert
 (= (+ (+ f010 f100) f001) 0.0))
(assert
 (= (+ f011 f020) 0.0))
(assert
 (= (+ (+ f011 f110) f101) 0.0))
(assert
 (= (+ f012 f020) 0.0))
(assert
 (= (+ (+ f012 f120) f201) 0.0))
(assert
 (= (+ f020 f010) 0.0))
(assert
 (= (+ (+ f020 f200) f002) 0.0))
(assert
 (= (+ f021 f010) 0.0))
(assert
 (= (+ (+ f021 f210) f102) 0.0))
(assert
 (= (+ f022 f010) 0.0))
(assert
 (= (+ (+ f022 f220) f202) 0.0))
(assert
 (= (+ f100 f010) 0.0))
(assert
 (= (+ (+ f100 f001) f010) 0.0))
(assert
 (= (+ f101 f010) 0.0))
(assert
 (= (+ (+ f101 f011) f110) 0.0))
(assert
 (= (+ f102 f010) 0.0))
(assert
 (= (+ (+ f102 f021) f210) 0.0))
(assert
 (= (+ f110 f000) 0.0))
(assert
 (= (+ (+ f110 f101) f011) 0.0))
(assert
 (= (+ f111 f000) 0.0))
(assert
 (= (+ (+ f111 f111) f111) 0.0))
(assert
 (= (+ f112 f000) 0.0))
(assert
 (= (+ (+ f112 f121) f211) 0.0))
(assert
 (= (+ f120 f020) 0.0))
(assert
 (= (+ (+ f120 f201) f012) 0.0))
(assert
 (= (+ f121 f020) 0.0))
(assert
 (= (+ (+ f121 f211) f112) 0.0))
(assert
 (= (+ f122 f020) 0.0))
(assert
 (= (+ (+ f122 f221) f212) 0.0))
(assert
 (= (+ f200 f020) 0.0))
(assert
 (= (+ (+ f200 f002) f020) 0.0))
(assert
 (= (+ f201 f020) 0.0))
(assert
 (= (+ (+ f201 f012) f120) 0.0))
(assert
 (= (+ f202 f020) 0.0))
(assert
 (= (+ (+ f202 f022) f220) 0.0))
(assert
 (= (+ f210 f010) 0.0))
(assert
 (= (+ (+ f210 f102) f021) 0.0))
(assert
 (= (+ f211 f010) 0.0))
(assert
 (= (+ (+ f211 f112) f121) 0.0))
(assert
 (= (+ f212 f010) 0.0))
(assert
 (= (+ (+ f212 f122) f221) 0.0))
(assert
 (= (+ f220 f000) 0.0))
(assert
 (= (+ (+ f220 f202) f022) 0.0))
(assert
 (= (+ f221 f000) 0.0))
(assert
 (= (+ (+ f221 f212) f122) 0.0))
(assert
 (= (+ f222 f000) 0.0))
(assert
 (= (+ (+ f222 f222) f222) 0.0))
(check-sat)
