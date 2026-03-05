sudo mkdir -p /Library/Preferences/FeatureFlags/Domain

sudo defaults write /Library/Preferences/FeatureFlags/Domain/SpotlightUI.plist SpotlightPlus -dict Enabled -bool false
