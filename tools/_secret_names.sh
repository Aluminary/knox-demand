cd /c/Users/Nathans\ first\ comput || exit 1
. ./.knox_secrets/secrets.sh >/dev/null 2>&1
env | grep -i -E 'CF_|CLOUDFLARE|GITHUB|GH_|GIT_' | cut -d= -f1 | sort
