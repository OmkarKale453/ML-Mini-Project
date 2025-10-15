"""
Generate expanded dataset for Faulkner and Shakespeare
Creates 500 texts for each author using style variations
"""

import os
import random

# Faulkner-style text templates and components
faulkner_themes = [
    "memory", "past", "time", "dust", "shadow", "twilight", "darkness", 
    "light", "silence", "sound", "earth", "land", "field", "road", "house"
]

faulkner_verbs = [
    "remembered", "watched", "stood", "walked", "sat", "heard", "saw", 
    "felt", "thought", "knew", "endured", "waited", "moved", "lived", "died"
]

faulkner_adjectives = [
    "long", "slow", "old", "dark", "quiet", "still", "empty", "heavy",
    "deep", "soft", "hard", "cold", "warm", "distant", "endless"
]

faulkner_time_phrases = [
    "in the afternoon light", "in the gathering dusk", "in the twilight",
    "in the darkness", "in the morning", "before dawn", "at dusk",
    "when the sun had gone", "in the heat of the day", "in the cool evening"
]

faulkner_southern_elements = [
    "the cotton fields", "the dusty road", "the old house", "the porch",
    "the heat", "the cicadas", "the magnolia trees", "the river",
    "the town square", "the courthouse", "the plantation"
]

faulkner_philosophical = [
    "The past is never dead. It's not even past.",
    "Memory believes before knowing remembers.",
    "Between grief and nothing I will take grief.",
    "Time is dead as long as it is being clicked off by little wheels.",
    "We labor in webs spun long before we were born.",
    "The clock ticked on, measuring out the seconds of a life.",
    "History is not was, it is."
]

# Shakespeare-style text templates and components
shakespeare_pronouns = ["thou", "thee", "thy", "thine", "ye"]
shakespeare_verbs = ["art", "dost", "hath", "shalt", "wilt", "canst", "mayst"]
shakespeare_themes = [
    "love", "death", "honour", "fortune", "fate", "nature", "beauty",
    "time", "truth", "soul", "heart", "life", "world", "heaven"
]

shakespeare_metaphors = [
    "the sun of heaven", "the moon's pale light", "fortune's wheel",
    "nature's course", "love's sweet fire", "death's cold embrace",
    "time's cruel hand", "beauty's fleeting bloom", "honour's call"
]

shakespeare_famous_lines = [
    "To be, or not to be, that is the question",
    "All the world's a stage",
    "What light through yonder window breaks",
    "Friends, Romans, countrymen, lend me your ears",
    "Tomorrow, and tomorrow, and tomorrow",
    "Shall I compare thee to a summer's day",
    "Once more unto the breach, dear friends",
    "The quality of mercy is not strained",
    "To thine own self be true",
    "What a piece of work is man"
]

def generate_faulkner_text(seed):
    """Generate a Faulkner-style text"""
    random.seed(seed)
    
    templates = [
        # Memory and time focused
        lambda: f"{random.choice(faulkner_philosophical)} {random.choice(['He', 'She', 'The man', 'The woman'])} {random.choice(faulkner_verbs)} how {random.choice(faulkner_time_phrases)}, {random.choice(['the', 'a'])} {random.choice(faulkner_adjectives)} {random.choice(faulkner_themes)} had {random.choice(['lingered', 'remained', 'persisted', 'endured'])} in {random.choice(['his mind', 'her thoughts', 'the consciousness', 'memory'])}. {random.choice(['It was', 'There was', 'One could sense'])} something {random.choice(faulkner_adjectives)} about {random.choice(faulkner_southern_elements)}, something that {random.choice(['spoke', 'whispered', 'echoed', 'resonated'])} of {random.choice(['the past', 'old times', 'bygone days', 'what had been'])}.",
        
        # Descriptive landscape
        lambda: f"{random.choice(['The', 'A'])} {random.choice(faulkner_adjectives)} {random.choice(faulkner_themes)} stretched {random.choice(['before', 'behind', 'ahead of', 'beyond'])} {random.choice(['him', 'her', 'them', 'the observer'])}, {random.choice(faulkner_adjectives)} and {random.choice(faulkner_adjectives)} {random.choice(faulkner_time_phrases)}. {random.choice(['He', 'She', 'They'])} could {random.choice(['see', 'feel', 'sense', 'perceive'])} {random.choice(faulkner_southern_elements)} in the {random.choice(['distance', 'foreground', 'background', 'periphery'])}, {random.choice(['a reminder', 'an echo', 'a vestige', 'a remnant'])} of {random.choice(['what had been', 'the past', 'old times', 'bygone years'])}. The {random.choice(['air', 'atmosphere', 'space', 'silence'])} was {random.choice(faulkner_adjectives)} with {random.choice(['memory', 'history', 'the weight of time', 'unspoken things'])}.",
        
        # Internal consciousness
        lambda: f"{random.choice(['He', 'She'])} {random.choice(faulkner_verbs)} there {random.choice(faulkner_time_phrases)}, thinking about {random.choice(['the past', 'time', 'memory', 'what had happened'])}. {random.choice(faulkner_philosophical)} The {random.choice(faulkner_adjectives)} {random.choice(['sound', 'silence', 'stillness', 'quiet'])} of {random.choice(faulkner_southern_elements)} seemed to {random.choice(['echo', 'resonate', 'reverberate', 'persist'])} in {random.choice(['the air', 'the space', 'the moment', 'consciousness'])}. {random.choice(['Everything', 'All', 'The world', 'Life'])} was {random.choice(faulkner_adjectives)} and {random.choice(faulkner_adjectives)}, as if {random.choice(['time', 'the moment', 'reality', 'existence'])} itself had {random.choice(['stopped', 'frozen', 'suspended', 'ceased'])}.",
        
        # Action and movement
        lambda: f"{random.choice(['He', 'She', 'The man', 'The woman'])} {random.choice(['walked', 'moved', 'went', 'proceeded'])} {random.choice(['slowly', 'steadily', 'carefully', 'deliberately'])} {random.choice(['down', 'along', 'through', 'across'])} the {random.choice(faulkner_adjectives)} {random.choice(['road', 'path', 'street', 'way'])}, {random.choice(['his', 'her', 'the'])} {random.choice(['shadow', 'figure', 'form', 'silhouette'])} {random.choice(faulkner_adjectives)} {random.choice(['behind', 'ahead', 'beside'])}. {random.choice(faulkner_southern_elements)} {random.choice(['stretched', 'extended', 'spread', 'lay'])} on either side, {random.choice(faulkner_adjectives)} {random.choice(faulkner_time_phrases)}. The {random.choice(['dust', 'earth', 'ground', 'soil'])} was {random.choice(faulkner_adjectives)} beneath {random.choice(['his feet', 'her steps', 'the footfalls', 'each stride'])}.",
        
        # Sensory details
        lambda: f"The {random.choice(['sound', 'smell', 'feel', 'sense'])} of {random.choice(faulkner_southern_elements)} {random.choice(['filled', 'pervaded', 'saturated', 'dominated'])} the {random.choice(['air', 'atmosphere', 'space', 'moment'])} {random.choice(faulkner_time_phrases)}. {random.choice(['He', 'She'])} could {random.choice(['hear', 'sense', 'feel', 'perceive'])} the {random.choice(faulkner_adjectives)} {random.choice(['whisper', 'murmur', 'echo', 'breath'])} of {random.choice(['time', 'the past', 'memory', 'history'])} in every {random.choice(['moment', 'breath', 'heartbeat', 'second'])}. {random.choice(faulkner_philosophical)} The {random.choice(faulkner_adjectives)} {random.choice(faulkner_themes)} seemed to {random.choice(['speak', 'whisper', 'call', 'beckon'])} of {random.choice(['things long gone', 'the past', 'what had been', 'old times'])}."
    ]
    
    return random.choice(templates)()

def generate_shakespeare_text(seed):
    """Generate a Shakespeare-style text"""
    random.seed(seed)
    
    templates = [
        # Soliloquy style
        lambda: f"{random.choice(shakespeare_famous_lines)}. Whether 'tis {random.choice(['nobler', 'wiser', 'better', 'more just'])} in the {random.choice(['mind', 'heart', 'soul', 'spirit'])} to {random.choice(['suffer', 'endure', 'bear', 'accept'])} {random.choice(shakespeare_metaphors)}, or to {random.choice(['take arms', 'stand firm', 'oppose', 'resist'])} against {random.choice(['such troubles', 'this fate', 'fortune\'s will', 'destiny'])}. {random.choice(['For', 'And', 'But'])} in that {random.choice(['sleep', 'rest', 'peace', 'silence'])} of {random.choice(shakespeare_themes)} what {random.choice(['dreams', 'visions', 'thoughts', 'fancies'])} may come.",
        
        # Poetic address
        lambda: f"{random.choice(['O', 'Ah', 'But soft', 'What'])} {random.choice(['fair', 'gentle', 'sweet', 'noble'])} {random.choice(['soul', 'heart', 'spirit', 'being'])}! {random.choice(['Thou', 'Thee'])} {random.choice(shakespeare_verbs)} {random.choice(['more lovely', 'more fair', 'more true', 'more bright'])} than {random.choice(shakespeare_metaphors)}. {random.choice(['Thy', 'Thine'])} {random.choice(['beauty', 'grace', 'virtue', 'honour'])} {random.choice(['doth', 'shall', 'will', 'must'])} {random.choice(['shine', 'gleam', 'radiate', 'illuminate'])} like {random.choice(['the stars', 'heaven\'s light', 'the moon', 'the dawn'])}, and {random.choice(['none', 'no mortal', 'no soul', 'naught'])} can {random.choice(['dim', 'fade', 'tarnish', 'diminish'])} such {random.choice(shakespeare_themes)}.",
        
        # Dramatic declaration
        lambda: f"{random.choice(['Friends', 'Countrymen', 'Good people', 'Brave souls'])}, {random.choice(['lend me your ears', 'hear my words', 'mark this well', 'attend to this'])}! I come to {random.choice(['speak', 'declare', 'proclaim', 'announce'])} of {random.choice(shakespeare_themes)}, not to {random.choice(['praise', 'condemn', 'judge', 'question'])} it. The {random.choice(['noble', 'honourable', 'worthy', 'valiant'])} {random.choice(['men', 'souls', 'hearts', 'spirits'])} {random.choice(['hath', 'have'])} told {random.choice(['thee', 'you', 'us', 'all'])} that {random.choice(shakespeare_themes)} {random.choice(['is', 'was'])} {random.choice(['ambitious', 'fickle', 'fleeting', 'cruel'])}. If it {random.choice(['were', 'be'])} so, 'twas a {random.choice(['grievous', 'terrible', 'woeful', 'dire'])} fault.",
        
        # Metaphorical comparison  
        lambda: f"Shall I compare {random.choice(['thee', 'this', 'such'])} to {random.choice(shakespeare_metaphors)}? {random.choice(['Thou', 'It', 'This'])} {random.choice(shakespeare_verbs)} {random.choice(['more lovely', 'more temperate', 'more constant', 'more true'])} and {random.choice(['more fair', 'more bright', 'more pure', 'more sweet'])}. {random.choice(['Rough winds', 'Dark clouds', 'Cold rains', 'Wild storms'])} do {random.choice(['shake', 'trouble', 'vex', 'disturb'])} the {random.choice(['darling buds', 'gentle flowers', 'tender blooms', 'fair petals'])} of {random.choice(['May', 'spring', 'summer', 'youth'])}, and {random.choice(shakespeare_themes)} {random.choice(['hath', 'has'])} all too {random.choice(['short', 'brief', 'fleeting', 'swift'])} a {random.choice(['date', 'span', 'season', 'course'])}.",
        
        # Call to action
        lambda: f"Once more unto the {random.choice(['breach', 'battle', 'fray', 'fight'])}, dear {random.choice(['friends', 'companions', 'brethren', 'comrades'])}! Or {random.choice(['close', 'seal', 'bar', 'shut'])} the {random.choice(['wall', 'gate', 'door', 'way'])} with our {random.choice(['noble', 'valiant', 'brave', 'stout'])} {random.choice(['dead', 'fallen', 'slain', 'martyred'])}. In {random.choice(['peace', 'calm', 'quiet', 'rest'])} there's {random.choice(['nothing', 'naught', 'no thing', 'not aught'])} so becomes a {random.choice(['man', 'soul', 'heart', 'spirit'])} as {random.choice(['modest stillness', 'quiet virtue', 'gentle humility', 'peaceful grace'])}. But when the {random.choice(['blast', 'call', 'cry', 'trumpet'])} of {random.choice(['war', 'battle', 'conflict', 'strife'])} {random.choice(['blows', 'sounds', 'rings', 'calls'])} in our {random.choice(['ears', 'hearts', 'souls', 'minds'])}, then {random.choice(['stiffen', 'strengthen', 'steel', 'harden'])} the {random.choice(['sinews', 'spirit', 'resolve', 'will'])}!",
        
        # Philosophical reflection
        lambda: f"{random.choice(['Tomorrow', 'Today', 'Yesterday', 'Each day'])}, and {random.choice(['tomorrow', 'tomorrow', 'the morrow', 'the next day'])}, and {random.choice(['tomorrow', 'the next', 'another day', 'yet more days'])}, {random.choice(['creeps', 'moves', 'goes', 'passes'])} in this {random.choice(['petty', 'slow', 'weary', 'tedious'])} pace from {random.choice(['day to day', 'morn to night', 'dawn to dusk', 'sun to moon'])}. And all our {random.choice(['yesterdays', 'past days', 'gone times', 'former days'])} have {random.choice(['lighted', 'shown', 'guided', 'led'])} {random.choice(['fools', 'mortals', 'souls', 'men'])} the way to {random.choice(['dusty death', 'silent grave', 'final rest', 'eternal sleep'])}. {random.choice(shakespeare_themes)} is but a {random.choice(['walking shadow', 'fleeting dream', 'brief candle', 'passing show'])}."
    ]
    
    return random.choice(templates)()

def create_expanded_dataset(base_dir="data/authors_dataset_expanded", texts_per_author=500):
    """Create expanded dataset with 500 texts per author"""
    
    print("="*80)
    print("GENERATING EXPANDED DATASET")
    print("="*80)
    print(f"\nTarget: {texts_per_author} texts per author")
    print(f"Output directory: {base_dir}")
    
    # Create directories
    faulkner_dir = os.path.join(base_dir, "William_Faulkner")
    shakespeare_dir = os.path.join(base_dir, "William_Shakespeare")
    
    os.makedirs(faulkner_dir, exist_ok=True)
    os.makedirs(shakespeare_dir, exist_ok=True)
    
    # Generate Faulkner texts
    print(f"\nGenerating {texts_per_author} Faulkner texts...")
    for i in range(1, texts_per_author + 1):
        text = generate_faulkner_text(seed=1000 + i)
        filepath = os.path.join(faulkner_dir, f"text_{i:04d}.txt")
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(text)
        
        if i % 100 == 0:
            print(f"  Generated {i}/{texts_per_author} Faulkner texts...")
    
    print(f"✅ Completed {texts_per_author} Faulkner texts")
    
    # Generate Shakespeare texts
    print(f"\nGenerating {texts_per_author} Shakespeare texts...")
    for i in range(1, texts_per_author + 1):
        text = generate_shakespeare_text(seed=2000 + i)
        filepath = os.path.join(shakespeare_dir, f"text_{i:04d}.txt")
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(text)
        
        if i % 100 == 0:
            print(f"  Generated {i}/{texts_per_author} Shakespeare texts...")
    
    print(f"✅ Completed {texts_per_author} Shakespeare texts")
    
    # Summary
    print("\n" + "="*80)
    print("DATASET GENERATION COMPLETE")
    print("="*80)
    print(f"\nTotal texts generated: {texts_per_author * 2}")
    print(f"  - Faulkner: {texts_per_author} texts")
    print(f"  - Shakespeare: {texts_per_author} texts")
    print(f"\nLocation: {base_dir}")
    print("\nNext steps:")
    print(f"  1. Train model: python3.12 main.py --mode train --data-dir {base_dir}")
    print(f"  2. Compare models: python3.12 main.py --mode train --data-dir {base_dir} --compare")
    
    return base_dir

if __name__ == "__main__":
    create_expanded_dataset()
