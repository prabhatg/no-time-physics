; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(assert
 (> m 0.0))
(assert
 (<= m 2.0))
(assert
 (>= (/ 1.0 40.0) (- (- (/ 116801.0 1966356.0) (* m (- (/ 86037099923.0 2409226563744.0) (/ 4187165845.0 200768880312.0)))) (* (* m m) (/ 8449345593795985.0 7720202696111313408.0)))))
(check-sat)
