# NotebookLM — auth & quota (Minis / Android)

`nlm` = CLI `notebooklm-mcp-cli` (0.21.3, pip). Profil : `/root/.notebooklm-mcp-cli/profiles/default/`.

## Vérifier

```sh
nlm login --check      # ✓ + nombre de carnets, ou Profile not found
nlm usage              # quota: rolling window / weekly limit
```

## Si le profil est valide — rien à faire

Les cookies tiennent des semaines. `nlm auth refresh` tente un rafraîchissement headless.

## Si « Profile not found » — capture via le Chrome du téléphone (adb + CDP)

1. `adb connect 127.0.0.1:5555` (débogage sans fil ; accepter la fenêtre « Autoriser le débogage USB »).
2. Réveiller l'écran + ouvrir Chrome sur NotebookLM :
   `adb -s 127.0.0.1:5555 shell 'input keyevent KEYCODE_WAKEUP; svc power stayon true; am start -a android.intent.action.VIEW -d "https://notebook.google.com/" -p com.android.chrome'`
   (Chrome doit être AU PREMIER PLAN, sinon `/json/...` pend.)
3. `adb -s 127.0.0.1:5555 forward tcp:9222 localabstract:chrome_devtools_remote`
   → `curl 127.0.0.1:9222/json/version` doit répondre `Chrome/...`.
   (Si le socket vient de naître : recréer le forward.)
4. Cookies par CDP — `websocket-client` en **retirant HTTP_PROXY/HTTPS_PROXY** (sinon RemoteProtocolError) :
   `Network.getCookies {urls:["https://notebook.google.com/"]}` → **23 cookies**
   (ne PAS prendre `Network.getAllCookies` : 68 cookies inter-domaines → 302 ServiceLogin).
   Sauver le dict JSON dans `/tmp/nlm-cookies-url.json`.
5. `nlm login --manual --file /tmp/nlm-cookies-url.json --storage file` → ✓
   puis `nlm login --check`.

Pièges vus : `nlm login` auto échoue (pas de Chrome desktop sur Android) ;
`nlm login --cdp-url http://127.0.0.1:9222` échouait aussi (httpx prenait le proxy du sandbox → « Cannot connect »).

## Quota

`nlm usage` → plan PRO_CONSUMER, fenêtre glissante / hebdo. Vérifier avant une série de générations.
