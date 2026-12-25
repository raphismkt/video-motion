#!/usr/bin/env bash
# Baixa dependencias (nao ficam no repositorio): GSAP, Three.js e a fonte Inter Display.
set -e
cd "$(dirname "$0")"; mkdir -p assets vendor
npm pack --silent gsap@3.12.5 three@0.170.0 inter-ui@4.1.1 --pack-destination vendor >/dev/null
for p in gsap-3.12.5 three-0.170.0 inter-ui-4.1.1; do mkdir -p "vendor/$p"; tar -xzf "vendor/$p.tgz" -C "vendor/$p" --strip-components=1; done
cp vendor/gsap-3.12.5/dist/gsap.min.js assets/
for w in Light Regular Medium SemiBold Bold; do cp "$(find vendor/inter-ui-4.1.1 -name "InterDisplay-$w.woff2" | head -1)" assets/; done
python3 -c "import playwright, PIL, fontTools, brotli" 2>/dev/null || pip install -q playwright pillow fonttools brotli --break-system-packages
echo ok
