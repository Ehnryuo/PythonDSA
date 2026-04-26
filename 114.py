import urllib
import urllib.request
try:
    site = urllib.request.urlopen('https://www.twitch.tv/smzinho')
except urllib.error.URLError:
    print('Deu ruim')
else:
    print('\033[1;34mFã de smzinho safado\033[m')
