import random
import time
base_keywords = [
    
    "river","mountain","forest","ocean","desert","valley","island","cliff","storm","breeze",
    "sunrise","sunset","moonlight","starlight","shadow","ember","flame","ash","mist","rain",
    "dawn","dusk","midnight","moment","eternity","memory","future","past","present","echo",
    "calm","fear","hope","pride","envy","joy","rage","peace","silence","chaos",
    "dream","focus","faith","trust","doubt","freedom","power","will","fate","luck",
    "wanderer","stranger","guardian","leader","rebel","poet","thinker","hunter","seeker","nomad",
    "child","elder","hero","ghost","shadow","king","queen","knight","sage","oracle",
    "key","lock","door","mirror","candle","coin","blade","ring","mask","scroll",
    "book","map","lantern","clock","rope","chain","stone","feather","crown","glass",
    "harbor","village","city","tower","bridge","market","temple","palace","road","path",
    "home","camp","inn","garden","hall","gate","ruin","fort","port","shore",
    "aura","signal","trace","pattern","rhythm","pulse","spark","drift","void","form",
    "balance","edge","core","flow","weight","depth","surface","frame","shape","tone"
]


def backup_gen(x, y):
    words = []
    for _ in range(x, y):
        words.append(random.choice(base_keywords))
    return words



        












