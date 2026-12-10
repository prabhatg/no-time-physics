# Independent raw-record reader

This reader does not import the published zero-crossing table. It performs a weighted linear fit of measured EMM shift in hertz against drive frequency in megahertz for each of the seven groups. The zero is `-intercept/slope`, with its uncertainty propagated from the full two-parameter covariance. The fit is intentionally simpler than the authors' analysis and serves as a transcription/model check, not a replacement for the published roots.
