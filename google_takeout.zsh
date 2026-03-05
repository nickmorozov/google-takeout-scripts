#!zsh
# https://www.quora.com/How-do-I-solve-a-Google-Drive-download-issue-with-large-files-the-files-keep-getting-canceled
# https://developers.google.com/oauthplayground/?code=4/0AdLIrYelbj7aJ5q0HXpHny1WJcLkbeUVBDdg5bLbTsG_98ttK2f7qRgeqzd3rwik-M_U2A&scope=https://www.googleapis.com/auth/drive.readonly

if [[ ! -z $1 && '-d' == $1 ]]; then
    ls -l *.tgz
    _red "Do you want to delete these files? (y/n): "
    read answer
    if [ "$answer" != "${answer#[Yy]}" ]; then
        rm -f *.tgz
        _green "Files were deleted."
    fi
fi


cd ~/_Takeout/

BEARER=YOUR_TOKEN_HERE
PREFIX='https://www.googleapis.com/drive/v3/files/'
SUFFIX='?alt=media'

declare -A FILES=(
    [1]='1uarVB0en0U8RLtb4IX63EPyw9c4FshQr'
    [2]='1DSXbPXHoQ1j9_ChSa-dBPyqp6APhbZeV'
    [3]='1SR0c53to9NdpNv_KzMq9topfZyn_Uumq'
    [4]='1xhiFI9iUKTOuaeTL8Pkj83IuZIoy0eDO'
    [5]='1vMp87-kSLozhZCHgnjuQv6XzvP_dRbck'
    [6]='1Z1lNbBiqHVdRORLNkcYLLHBUEdhS2_Rq'
    [7]='1ODc1M6tDEbRRrsqXsYgPRjK9EadS679M'
)

echo "Downloading all files in background..."
for name in ${(ok)FILES}; do
    file_id=${FILES[$name]}
    _red "$name => $file_id"
    (quiet ls "$name.tgz" && _red "Already downloaded, skipping...") || curl -H "Authorization: Bearer $BEARER" "$PREFIX$file_id$SUFFIX" -o "$name.tgz" &
done
wait
_green "All files were downloaded!"
ls -l *.tgz
