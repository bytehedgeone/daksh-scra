## ----------- Banners | Credits | Console Output Decoration ----------- ##

GITHUB_REPO = "bytehedgeone/daksh-scra"
GITHUB_URL = f"https://github.com/{GITHUB_REPO}"
WEBSITE_URL = "https://www.coffeeandsecurity.com"
AUTHOR_EMAIL = "d3basis.m0hanty@gmail.com"
AUTHOR_TWITTER = "@coffeensecurity"

AUTHOR_BANNER = '''
=============================================================
Daksh SCRA (Source Code Review Assist) - Beta v{version}

Developed by: Debasis Mohanty
Website     : {website}
GitHub      : {github}
Twitter     : {twitter}
Email       : {email}
=============================================================
'''

def print_banner(version):
    print(AUTHOR_BANNER.format(
        version=version,
        website=WEBSITE_URL,
        github=GITHUB_URL,
        twitter=AUTHOR_TWITTER,
        email=AUTHOR_EMAIL,
    ))
