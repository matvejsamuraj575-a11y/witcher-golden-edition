#!/usr/bin/env python3
# v1.2: main menu rewrite (witcher-style list)
import base64, zlib, os, sys
SRC = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
WLA_B64 = (
'eNrVWNtyG7cZvtdTwLzILKcyLNVOm1qWGlrayEwlSiVpu5m2w4G4oIRoid0sQFGaRDO23E4u1Onxus10pg/gpnHHsS35FXbfqD+A3eUeJTrJTf'
'eCuwT+w4cf/wnwyfCQ7FM09MZ4yrhLpBesLCywse8FEhHuBB5z8DbhbESFXClODD0uKZe4rV+10/4Y7xpFIAl+gxKlJ/D9CXdcWpqZMmefSpiV'
'0uN1s316LB8xOq2d94hCX5g9xoRzTxLJPI47Hu9MXHelTOP7YB2fSPWFW76/rv+1hpIdMXlSZhh6ATW0MYlhqCFMbLSu3scyoU2IsxujaQnjNN'
'DU+qto0Bz9MeVHLPD4WCnoep78qDc3YZsLSVxXiV7wJ3suG6KhS4RAj5kcHtBgi0y4eieLRACeckegkoXQ5wsIHj9gR0RSJJTBh2jEOHER4xLt''2t3tdq/X3un0Bl37lw/tXh+touWlJdCcZUw2WUuYCPV3JUdgfATtSb7rkpNF9RGvIpb04c4RDQLm0JjNk3QoqYOOYDuQx9cDCmIs44hIkCPqaH'
'4+pD1QSZvxStQjJj5sQ8pTQbwyo6Vy3eyygm91MaDzJuBPsYEGU2PSgRvbtBnj1czpYsEoYDRHybh/0nZADjh4L53OKkwHMeje4Vse31+HHTzc'
'YgJg0MA6QjfXMqtRjwxOCiPq+ZQcETyRzMWtICAnSsC9ngwY319DzBeAicOOVFGtWRlEZXE2n4xpoGPvnh7lEKcdKqdecKjSSTAiQ7qGOFM6ag'
'kwRHdxTFQpnh4w2FMLxOEDIrYh8myXKncH6mbFulOwVVoBlVo4yOJg41hQlVb1sJFSi5l46FtN9N576Ib+t+V5/h4kxXr1c9irDT8txwmoEGuI'
'wIfeEKaskpmqtkjBMpp7ftuUbJTRhwigMPLmsE/WTgQSgokhb5QXfSeW3VReh0G4ZZbZIWMKZv0RatxFDXgRNfjAEwkWWEG92tOF+UbLIwqsAs''KEPfblSb2ddOXBY3JIVTha8oCJRdR4zG5+xFB4Eb5A4dvwMvwmfBW+jv4YfRn9JbxoLMZcW3Zns/9gsLXT2WxiceBNq0x4iqgr6Dtpb++i6Cx8'
'Eb4OX0S/A+0X4fPYeHHVVIVI19SH4HkCf+oxbjUQAmCw5ua7wVvIgx0SSHXIso+H1Fe+jGiV5WpxG5MB4PBbMNqL8MIA13lgG7YbaqFVBNh7sN'
'PtVyPMowuonAQcEuGEzshOMyxxZalMxPfNXJ46Lj91DPF0Nt3HKkzersjZnp7OeXWOZa5UH5fwHqzXxz4Q28dUG7lgnnkMEq/hCsAxhcaccs5q'
'9cfgXXUGUnN5dWqkVpfaYkWwwYjr7dcpVLU48FRrU6d2RpFXPhuvhZAz7TCl1/+NiatBAYGEoirqICXzeUDJaB2cUmDBTgRpY2ap0m1a9zjEZu'
'i12IQQ686vmYMe0M8mcCTYpcGYCQGRLNqjDqUOdbJBFtARZOGDh+1k8HSuTqxLxUTn9XLDlUxdryNpC7XMomtkJJtOtHhm6R2QgDq7IJwGFAqS''QMKHzcmHDsyKYuCY7gg5dATkwleZyQxZDZfwgaqLkEgbjQxLolsfGsBbpEEJhx7mOuCmZC/us64hLEIhe8ox+ky61GqEfw6/iZ5Ayn+Koqfweh'
'J+rX+fN0ocSSbVleL34WX0FOrFcxR+bTjPwpfwrXLwTagf8FrUVSx6Ep0hKCf/js6jLyFHX6IPbi/dxij8CrS8DN8obXfR8s9+jJd/8gFexu/f'
'VfNZ7fmdiM9utsOkbn8Z9yeyYIgCTdEAmkWtqK0++ic+tXI1Lh3G/U927cH6VqvXG/TtX/WrZDyAw4rVSPAvVeBPSTUW8ICSZfUBQJOVpnY9wS'
'DcqMkJsF9fZRuD8GV0Fv0BNuJP4DyWs4imzXJej11PuRjYyaDZj9E0sfRiP4TPgI2LtVC1NDcU69VNTS4AzIFFxVWcQBR/scbWNSjVRT78q/JL'
'WDj42PM6j/0uFf60ZPEO3Sc5i/8DXPuN6iq0Cj7RpTnLk1FQlWSuyokZA+x5nksJB3LibAaEq8S3inIXABhsPDzsUXc0ExZbKLmMwX46g7t2a2''MAbmt3O62tQa+/021t2s2SxVdXUf4eBs/O3oPNbqvTtzdWSjCnAZP0h8H5uNvu2z84UO25WWN+8QW6kUVd9OP8xQwub5tZQmVLrbKPiaNf//bz'
'uffiXcxxWq244pok452nV1RXc3uTltbiYlVFdaWlrmJiS6x7Dl1EH8ZXYuly0Qy6yEwDI8ztK1MbUaK6btfozenMaciJfMd6n/TJGSTaTXLpi4'
'lNOD52wXMqkl1VeqrcmEb4d1UUkamFcKq6hEIJBe8/UBDPVfmDATX4X0hp8U0PpsewWIdIcgsokTiBnm18SxXYDW/KXY84txQycSuG21i84nh3'
'7TnMtPFFX1GPuepDgXmtxv+x6kBLpVQHmZln4hFxmUpqEGnxGNSZRzTQ8d9E91DhEhFvtfrgsINHdld5cNHWRWpmvtLsWXs2qVqUQlrXpmW6sR'
'zJL+xPIA7tOOmr/GM+vs+5qQpbRfVUG50VUu3N6SEqA+n/dPcqG4KaZuCf0Pc81ZcVb8KL6BwO/0mURecoegYxBSPPTH+qWk7oEF6rAh6dz9kj''nF5RzNM0U1O7T4rngVw+yRtf0zer+zVIBuoaqygNhneJPKhysBlH/IXFZE9U+PVma9sebLS72KV8H2Spm7LlisYvEZOSraE7S82MngbGWN+0lP'
'SVWG+i2z8tqMhfSOsdboR/gyPDmd6yy/gWx0gq8GauN1quf0Cs5dF1zlSp7l+p35QukaLzu6rDfAVg3oLDPQHH+vbqVP0brnL8WxDxNnwVPatL'
'29ctZQnfeX/U/J6ZOX8JYwRbMeMNk8jUtXMp+mdjuehfW702/H+ONHAEp7lRmrVOF/4HtgUmiA=='
)
LAY_B64 = (
'eNrtl19P2zAQwN/5FFH2OK1pQ+kKIsCoQDDxMK3V9li5iZtYOHbkuBT4FNUAqYzxZ2PSHkDbV/FH2iVtR0rTlo22SBN5SXI+23f3u7s4y6v7Pt'
'X2sAgJZ5aey2R1DTObO4S5lt6Q9VdFfXVlbnlTIB/voAPekBrMYOESYo7gxLF0T8pgyTBC28M+CjNdecbmvoGCXUPg0OjKdK37sETjlapN4kjP'
'0n0kba8aIIGZHNDxMHE9eU8JLNr2kYs/ENyc2KJ/lEJhW/qaI1AT1Sg2mgSUsKjW3ISKjSiuHATY0m2Yi0VJ8EDXDDBsOjbVkL3rCt5gEPEX+W'
'zn6my4QxhGogvnERs3BQqqNgdvkkpcEHhHMs4PSBRJwPWBNVyB9og86EWjOqh4X8ODhQ9hM9ABHyp4X44IXLppD7JfwsqWXtna0D5uV0pbG+/v''huqgu4l8QsGqEAtS759VJoeAd94Mg355iVMugIKziArziTkUS3CsHCA7Lp5sxuzwmbZv6ky11LU6Vz/UibrS1Ce4Hatb9QXEn1XrL/3NDfW3iF'
'6jBXOUv12Hx5Wmmc06wVBX00d9JFzCKjwAC/vGhxSrjx1EKSQtPLHGEBBR+1p7SRyjDAneCKNxffKUxnnQoTgxTItoMV/MDy28uwEf7UetI4SQ'
'j+1cpjkKWW4MsEJyvL+TOb2sigxYb0jJ2SCedcnewbKzYZMfZKPa6khdQTl9U7cP5vSG0hIKILpSNHA6qnp8peE1C0m8g5W2kB7PtZ7QjnYwpE'
'As7HX9qRI2H0+4DE6Ce+FsKJsplM+B8FdgfKUu1Cm0zvaMWGdHs/7/UJcgmoJTmuxGs4Z9BF/JU/hGXgL040mCxgXHtvPPoCPQbzlhT4f4Eur4'
'GOr4TP2Es1E76t5Q37+eYU8H9jYL4TRPn473ddy9W9DHL+AQHPPWQNSOxSdQ6+fqRp1o6jvonEJW3EwyE2rzqFA0U49qCyMzIfeP33Ij+d8XvS'
'f+0VfmfgMH2uWK'
)
open(os.path.join(SRC, 'app/src/main/java/com/winlator/WitcherLauncherActivity.java'), 'wb').write(zlib.decompress(base64.b64decode(WLA_B64)))
open(os.path.join(SRC, 'app/src/main/res/layout/activity_witcher_launcher.xml'), 'wb').write(zlib.decompress(base64.b64decode(LAY_B64)))
t = open(os.path.join(SRC, 'app/src/main/java/com/winlator/WitcherLauncherActivity.java'), encoding='utf-8').read()
assert 'BtnSettings' in t and t.count('R.id.BtnSettings') == 1 and 'R.id.BtnAdvanced' not in t and 'spinnerWrapper' not in t and 'BtnHost' not in t
import xml.etree.ElementTree as ET
x = open(os.path.join(SRC, 'app/src/main/res/layout/activity_witcher_launcher.xml'), encoding='utf-8').read()
ET.fromstring(x)
assert all(k in x for k in ('BtnPlay', 'BtnSettings', 'BtnController', 'BtnJoin', 'BtnInstall', 'StatusText')) and 'BtnHost' not in x and 'BtnAdvanced' not in x and 'SpinnerResolution' not in x
print('Main menu rewrite: OK')
