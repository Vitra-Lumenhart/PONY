CC ?= cc
CFLAGS ?= -O2 -Wall -Wextra -std=c11
FUSION := third_party/xio_fusion/Fusion
BUILD := build
.PHONY: all test clean model
all: $(BUILD)/pony_imu_replay
$(BUILD)/pony_imu_replay: src/imu/replay.c $(wildcard $(FUSION)/*.c) $(wildcard $(FUSION)/*.h)
	mkdir -p $(BUILD)
	$(CC) $(CFLAGS) -I$(FUSION) src/imu/replay.c $(FUSION)/FusionAhrs.c $(FUSION)/FusionBias.c $(FUSION)/FusionConvention.c -lm -o $@
test: all
	PYTHONPATH=src python3 -m unittest discover -s tests -v
model:
	blender -b --disable-autoexec --python-exit-code 1 --python model/build_joel.py
clean:
	rm -rf $(BUILD)

.PHONY: demo check check-model
demo: all
	python3 tools/demo.py
check: test demo
	python3 tools/verify_upstream.py
	cd optics/r001 && sha256sum -c SHA256SUMS
	cd optics/r002 && sha256sum -c SHA256SUMS
	node optics/r002/test_lookup.js optics/r002/index.html
	node optics/r002/test_lookup.js optics/r001/index.html
check-model:
	blender -b --disable-autoexec --python-exit-code 1 model/PONY_Joel_Reference_R002.blend --python model/check_saved.py
	blender -b --disable-autoexec --python-exit-code 1 optics/r001/PiDog_V2_Reference_R001.blend --python optics/r001/verify.py
	blender -b --disable-autoexec --python-exit-code 1 optics/r002/PiDog_V2_Reference_R002.blend --python optics/r002/verify.py
