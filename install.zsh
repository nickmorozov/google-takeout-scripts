git config -f ~/.gitlocal user.email "mail@nickmorozov.net"
git config -f ~/.gitlocal user.name "Nick Morozov"

if [ command -v brew &> /dev/null ]; then
  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
fi

if [ command -v git &> /dev/null ]; then
  brew install git
fi

cd $HOME
git clone https://github.com/nickmorozov/dotfiles.git .dotfiles
cd .dotfiles
./install
