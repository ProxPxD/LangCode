import ipaparser
import ipaparser.definitions
import ipaparser.features
from ipaparser import IPA

transcript = '[ˈpʰɹɛʔt͡sɫ̩]'

ipa = IPA(transcript)
print(ipa)
print([str(symbol) for symbol in ipa if 'consonant' in symbol.features()])
print(list(ipa))
all_symbols = list(ipa)
symbols = [all_symbols[0], all_symbols[-2]]
for symbol in symbols:
    print()
    print(f'{symbol}:')
    print(f'  comps: {symbol.components}')
    print(f'  feats: {symbol.features()}')


print()
print('Feature Kinds:', ipaparser.features.FEATURE_KINDS)


