TARGET = iphone:clang:12.4:8.0
ARCHS = armv7
PACKAGE_FORMAT = ipa
TARGET_CODESIGN_FLAGS = -S$(THEOS_PROJECT_DIR)/EightFin.entitlements

include $(THEOS)/makefiles/common.mk

APPLICATION_NAME = EightFin
EightFin_FILES = main.m NFDownloadManager.m NFDownloadsController.m
EightFin_FRAMEWORKS = UIKit Foundation AVKit AVFoundation Security SystemConfiguration
EightFin_CFLAGS = -fobjc-arc -Werror=unguarded-availability

include $(THEOS_MAKE_PATH)/application.mk


# Seal the final resources as well as the Mach-O before Theos creates the IPA.
after-stage::
	$(TARGET_CODESIGN) $(TARGET_CODESIGN_FLAGS) "$(THEOS_STAGING_DIR)/Applications/EightFin.app"
