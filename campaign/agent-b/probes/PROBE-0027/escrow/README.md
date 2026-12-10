# PROBE-0027 · escrow

`vault.tar.enc` holds the sealed world, its salt and Agent B's seed contribution, encrypted with AES-256-CBC (PBKDF2, 200,000 iterations). SHA-256 of the file: `556b1a2bcbdefb2279a67da78a2813cb0020e618d7036e66823a4afb2321afa9`. The key is kept outside the repository until the reveal and is published with it. Decrypt: `openssl enc -d -aes-256-cbc -pbkdf2 -iter 200000 -in vault.tar.enc -pass pass:<key> | tar -x`.
