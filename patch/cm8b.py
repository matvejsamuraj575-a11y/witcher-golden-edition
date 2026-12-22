#!/usr/bin/env python3
# v1.2: settings tab + manifest + exe picker
import base64, zlib, os, sys
SRC = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
SJ_B64 = (
'eNrtWN1u2zYUvs9TELmSUFdwUmBrkSybHRuBUS8O7C7pVgSGKjIOEYViKUp2VgRYtstd7DKv0QHLTbbmJi9gv9EORcqi7dhOihTbRQUYkvhzvu'
'98h+eQFveDE79HUBCden3KQl9GYmNlhZ7ySEjkMywiir0gYpIw6TWy28Z0dxR71YThkMz09CnuEelVhPDPKtjnkoh5Y6qJlBGb19vhlDEyS23g'
'+ZwDee5L9eRVON/O3iqBpCmVZzCDJ29DGqAg9OMYHVAZHBPRIVJS1ovzYYgMwDUcoxkD6P0KgosLmvqSoFj6EowdUeaHqCMFGHlziNr1Tqv5w6'
'tGa7eDvkHvV9fWn5cHX6+XV0tode2rcnnwoqyfX6yXB2vl5+XV840Hme02K9V6szB+ewnWkTP8c/T76GL06+iX4Y2bg91eAprqG34Y/g2/j6ML'
'Nwe/vVTo0PkPdFyPLjz3fkxq7cZ+va3xZSIY5cpiCpEgJ+rpZ8qye0pFL1QPvdDHNHqIcdvFVxkEcvaT8MRnJQT+XQ2vhzdA+2r4cfjX6LfhFX'
'h9Mfoj82w/45EPz5p+AkLIaXHCdpp6DBU7zYmWnYxi0XQvrgftyt5ergQepJnXkDkEP8MPsmC7W3u9/7Jwdk9EkAlPRxcQwRvw/Hr4IeN7ACi1'
'Z7UJwhned62UCEExMeiRJIEkGKWQIChi24IAG0enKIr9lOAGA24sIB1gSFyzxNUVJ5wIbzznjsEbxVgit3Vh2Kek77S90D+LEshDkzndvs61bm'
'ySzTV81WUSGsX63iZxFCaSRgwEAcGwMlk9a2AwC1WgMz3KojFlqQbiw9sCK3rEfAsHAirJYhNmiO2QXeM2dbC3kCCxaQJrjPQnR2058pjGpXGt'
'GysYQ5ELSdfw6VJJTkuzxcDyoMDxQOyaiHgt6jNFXUmWiIA4y0Cgl2OYlKHZUZ6WXiEYMKfAXSoFFumjSTFRMCyuBcbnkkGvHVuCAnOpBH1YNY'
'+mwWQZsZhaKJ9LBbP8bRksVFsHyqRanA08AI/LJRWh8bOaYl6sXMy00lUK6EJnsWMn3OOCHMWZTq4H5wI92pkY8rL+Y7ez3a7Xd9Wel2/E7t0Q'
'NZF+IoRegwBhtsM5AEqqT0V4bWIMINlOY0EcRQI5SlyayQe3TfsQ4oWE9eQxtD954iJ6hByr8w099Mi7xA9jJ5fZdYso0cUo5iQwi2A6pq2Dwm'
'B9HPcl1vPtddZ83jNtXwkMAMVioktqV4eEsD3Ci6NdLqEjMEYW5XoxRfsxd4qVGMUcQ62YtJhfizUg6fR0gps0hh0WEkyVi+ljtc43ldnenFn2'
'3j5xVEDmVGzOCPZkZz7M5rdbiBcVKlXIqh2lpSzVeQT1K4xg8VM8Da2uO9JgzoHc0+lBMJWOO2MnvzyeLK0B9soHfoeu+qMQnjlW9NR1fi+ddi'
'PgxXr3lQo0KOyeL1piX6L+OFHPy3Jejf5vEbcqxJeQP1LIi31yvEn852Efv+jvGuitZAfm+8qdfyyqRb/F15qlV8w2UDwZBz1FT7dmJIM/a2L8'
'9SJbTfqzjTld2l96vO99ysaByD6QuO7d5Kt+cDKPuOqbJK1a5hFWNmh87LhmyvnK+cq/fcAePg=='
)SX_B64 = (
'eNrtV91O2zAUvucpouxm00TTZIWliPBTEBISgolWY3eVcUxi4diW41LKUyBtCMbExKZd7HH8SDtpU0ihLR0riItVSlXbx+ccf9+X49PF5eOEWU'
'dEpVTwwHZLZdsiHIuQ8iiwW/pg1reXl2YWNxRKyBbqiJa2YAdPFxAPlaBhYMdaywXHSXFMEpSW8vkSFomD5KGjSOrkc7aV/1hgXU/NNg11HNgJ'
'0jhuSqQI1/dsYkKjWN8xgow2ExSRj5S0p+b0xihVOLBXQoXaaJ8Rp03BiKjmflQwwYiRRkeSwMawl6g1JaRtOZDY0+S0j/BhpESLA+KvqtVy99'
'MLWMdKMPY0YQ9oz7MUCmy0apEM+y3KCVK5HP4hZlsh2cQC8CsaCUVhjHRXkSBNTQHs2+VIoSOqO33gmzHYn4CPoo1EYU/BXiWUWcYNcqzHIDQ8'
'kYmyzY0SpCLKG0LCSzQPMW/WNUQObHNlTs0P89Ncm+/mq7k0FwWMweUGSiiDM6VE0YPBzXV6Airz/PSO0zXBhAIxhFU0/66whxENsNQlwl0Eyi'
'WvJ5PnhMArD4HgGiA4h+8z8xueK3Nhzv4SBNcdBYKP3qM572EQ6pJyTtSNXVbAVt7S0MkXdkkqWCuT3qhi5fkDZ3skQAMSKb7bt2Un7WXULTvP'
'zZ/rD+Hvc5fBX8DbpTl9ccytKwq14j9rd1hb/zQLdedbVnWs1x92dxo7229eHHd7cED5AsmrtbQW/H7aNc33KGdIi5E5T7ec+pPcKNbe5vbWam'
'Nnd2J+VxlbQzLNL/aJKC7IYq4oi3vUu/4ItPuTOIvgaIV42m8THmifvMo4HbhD1kbeygPtVCXsn/IB0muw61kIdysjD1MTkF4ypss4h+fLNCVA'
'5kOMK0Ml4I+VgPc4BTjF9jIb3za42ajwV2Rp5g93kLps'
)PO_B64 = (
'eNqNUs1uEzEQvvMUo5xsJbjlSkulQJa0IrRSuxKgKorcrJOY7p/s2W6iqhLQ3jgg8SQBgfipCq/gfSPs3U0IUQ7MZezRzDfzfTNpdhbKIWjkaN'
'1FIgNI5fDcmwryJIlRTBGGladweQ9qe80vOMtQhqytFJ/1pMbdE1QyHu/BSIZCwyPr48DCPHVfQneWtXIEpMxhUntRijNCV6Gd+QnXyCJ+Lnzb'
'mNQDtKBhPkInyeMw4cFWl0dCb72QOJwIBebOfC3eARNTAcWNmZsf5tb8Mp8brRqt5x12/f1B7+iwS5meJPnqTM6UwEzFf2NXy1fF7LQPsWtZUn'
'PjY1KSJ7HIFynb/RXQUaKAyBhB2pLtHet2KwQWiniMExtpNmkVOpV9m7R4Mp2d6RKRdNvPvUHn4LiuIRSa8GCliWvO40DZxU0ZT9NhEqUc3Yu1'
'Q6GwI3mYjNnjTIaBUAsp6T/MnTEt0JcYCmJFLt6bT1bON+Y7OD3NF3NbfADzzcr6u7gu3pqfZt7YjHGAItKkJNICErQgp3B/b22/C0uVGOnlTE'
'wEEgllaYaVnOSZ92rgvfRateBjgSSn1JELZ+vr+4/bcbQsqbm5ewgNq2Mld95fO5GT/aNjf/ONLG9jE/mV/Ks/Gm8P1g=='
)PN_B64 = (
'eNqNVE1vEzEQvfMrRjl5leCWa1uKWrKkFf1AbSRAVVS5WScx3ewu9myTgioB4saBAqooIKAgbuUART0g1P6GyV/gl+DdbNIligRzsdeeeZ73nr'
'1RvOWrOhgUaIedUHkQqfq225Xsehig7CLU+6MDDy9BFvfEjuAxKp/PaS12l5TBmXXUKmjOQkP50sBVOwaehbmRfDJnelirGsDSHK6M245wlzl5'
'6CSqoTDI22JbVu3BLGugBAV6CeWwE/ih8CYqoi3NxG2F9ZbUQGd02nsCXHYl9J7SN/pJv+icTgqlDG3JXalUFzaXVlcqDjetsJPvKQktMdbBxd'
'recNZnBvVYaxmgpWYPuSWwNWgsB9RP3ahBkHSXqpAwxTDViQWyM0iZrOXKGqEGpiy2siWT03aY6SNwXwZNbNmVYnFUpawtLX1blGZvqBo38ZZJ'
'N1hlbtndLC+uZRjMgSJcGSE9KLMIFofL+7HwDcuYOnAtRS9Cwab+fv0c6KT3jL73Hll9zwowleyOEyyhKQJP29vU5SKK6mE7EpjM+JwvNZaV8M'
'Mmn4+V70k9lPGvzpLgRmJVoS+ZdZ6O6QUd0BEdAn2hfXpD74AO6ZVdOS6Mr12WxohmWt17TKf0g84T76Ysn2LmjFEPpL2AY8sXUbYNSyUqAfNK'
'0HHg8uyIC4OItGyYIRUuPYXM4VGMfZvYTffupnvHLWXnNiWyjuMkmvi7o1fxP97BhQ95Nn3Uf96BkTexvrC6Vh3/KIbejldoRcaohT8fI4aBlf'
'ljatABfaK31qH31p4j+mCt26fP9LWQF3HwkxkINg4/18/eH0vKgCM='
)MO_B64 = (
'eNpTUEAAm8y8ktS8Et20zJyS1CI7LgU0YJOYXJKZn6eQmJdSlJ+ZYpWXmJtqqwTl6UE060HU6Pk6evop6WMxIzmxJDU9v6gSvykwVXo+jqF+zh'
'6uQehm2ejjcKyNPsgFZZkllXZcAOJoPys='
)
MN_B64 = (
'eNptj8FuwkAMRO/5img/AO5VU4HaQw+VOKRSz2bXJBYbO7Jd2qD9eKCA6CFzGtnzxnJdX/UM0elAPtXASYXSE8OATYgyLH6IM7jo4os89qgtuh'
'N3tr4hoar/6c57j5eClfmUcbkex8/L4A10P5/H31HUMTVhB9lwPmRREXmjhOzgJNwEQzbR+XgU3lH32gN3aE3Y47QV0FTu5p1SQi7y6CvXCy0d'
'8WY/YJJvLzZAzmjePvZn1M7vF4YDdX90WL5U1QlUv3Pa'
)open(os.path.join(SRC, 'app/src/main/java/com/winlator/WitcherSettingsActivity.java'), 'wb').write(zlib.decompress(base64.b64decode(SJ_B64)))
open(os.path.join(SRC, 'app/src/main/res/layout/activity_witcher_settings.xml'), 'wb').write(zlib.decompress(base64.b64decode(SX_B64)))
m2 = open(os.path.join(SRC, 'app/src/main/AndroidManifest.xml'), encoding='utf-8').read()
anchor = zlib.decompress(base64.b64decode(MO_B64)).decode('utf-8')
newact = zlib.decompress(base64.b64decode(MN_B64)).decode('utf-8')
assert m2.count(anchor) == 1, 'manifest anchor'
open(os.path.join(SRC, 'app/src/main/AndroidManifest.xml'), 'w', encoding='utf-8').write(m2.replace(anchor, anchor + newact, 1))
s = open(os.path.join(SRC, 'app/src/main/java/com/winlator/WitcherSetup.java'), encoding='utf-8').read()
old_pick = zlib.decompress(base64.b64decode(PO_B64)).decode('utf-8')
new_pick = zlib.decompress(base64.b64decode(PN_B64)).decode('utf-8')
assert old_pick.count('{') == old_pick.count('}') == 3 and new_pick.count('{') == new_pick.count('}') == 4, 'braces'
assert s.count(old_pick) == 1, 'pickExe anchor'
open(os.path.join(SRC, 'app/src/main/java/com/winlator/WitcherSetup.java'), 'w', encoding='utf-8').write(s.replace(old_pick, new_pick, 1))
assert 'ПЕРЕСКАНИРОВАТЬ' in open(os.path.join(SRC, 'app/src/main/java/com/winlator/WitcherSetup.java'), encoding='utf-8').read()
assert 'WitcherSettingsActivity' in open(os.path.join(SRC, 'app/src/main/AndroidManifest.xml'), encoding='utf-8').read()
act = open(os.path.join(SRC, 'app/src/main/java/com/winlator/WitcherSettingsActivity.java'), encoding='utf-8').read()
assert act.count('{') == act.count('}') and 'R.id.SpinnerWrapper' in act
print('Settings tab: OK')
