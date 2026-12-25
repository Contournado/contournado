# The tools a Contournado build needs, in one image:
#   docker build -t contournado-tools -f docker/Dockerfile .      (from the top of the repository)
# tippecanoe (Felt, BSD-2) is built from its release tag; pmtiles (Protomaps, BSD-3) is the release binary,
# checked against the SHA-256 written here; GDAL and Pillow come from Debian.
FROM debian:trixie-slim

ARG TIPPECANOE=2.79.0
ARG PMTILES=1.31.2
ARG PMTILES_SHA256_AMD64=3ed7dbf4ec2e6dfe5e25b6f70d1ffc932729f93c86db353bf514dd71010a312f
ARG PMTILES_SHA256_ARM64=f8bd47e7ea866863489cad588fbaf2f31f42e5821f7a03f009b3769f05801cb1

RUN apt-get update && apt-get install -y --no-install-recommends \
        build-essential git ca-certificates curl libsqlite3-dev zlib1g-dev \
        python3 python3-pil python3-numpy gdal-bin python3-gdal \
    && rm -rf /var/lib/apt/lists/*

RUN git clone --depth 1 --branch "$TIPPECANOE" https://github.com/felt/tippecanoe /tmp/tippecanoe \
    && make -C /tmp/tippecanoe -j"$(nproc)" && make -C /tmp/tippecanoe install && rm -rf /tmp/tippecanoe

RUN set -e; arch="$(dpkg --print-architecture)"; \
    case "$arch" in amd64) a=x86_64; s="$PMTILES_SHA256_AMD64" ;; arm64) a=arm64; s="$PMTILES_SHA256_ARM64" ;; *) exit 1 ;; esac; \
    curl -sSLo /tmp/pm.tar.gz "https://github.com/protomaps/go-pmtiles/releases/download/v$PMTILES/go-pmtiles_${PMTILES}_Linux_$a.tar.gz"; \
    echo "$s  /tmp/pm.tar.gz" | sha256sum -c -; \
    tar -xzf /tmp/pm.tar.gz -C /usr/local/bin pmtiles; rm /tmp/pm.tar.gz

COPY tools/contours.cpp /usr/local/src/contours.cpp
RUN g++ -O2 -std=c++17 -o /usr/local/bin/contours /usr/local/src/contours.cpp

# last, so that a change here leaves the rest of the image as it is
RUN apt-get update && apt-get install -y --no-install-recommends libosmium2-dev fonts-dejavu-core && rm -rf /var/lib/apt/lists/*
COPY tools/ways.cpp /usr/local/src/ways.cpp
RUN g++ -O2 -std=c++17 -o /usr/local/bin/ways /usr/local/src/ways.cpp -lz -lbz2 -lexpat -lpthread
COPY tools/borders.cpp /usr/local/src/borders.cpp
RUN g++ -O2 -std=c++17 -o /usr/local/bin/borders /usr/local/src/borders.cpp -lz -lbz2 -lexpat -lpthread

WORKDIR /work
