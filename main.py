# data-prep-kit — Lightweight ML data preprocessing
import re, math, collections

class DataPrepKit:
    def clean_text(self, text):
        text = re.sub(r"<[^>]+>", "", text)
        text = re.sub(r"https?://\S+", "", text)
        text = re.sub(r"\s+", " ", text).strip()
        return text.lower()

    def normalize_numeric(self, values):
        mn, mx = min(values), max(values)
        rng = mx - mn if mx != mn else 1
        return [round((v-mn)/rng, 4) for v in values]

    def standardize(self, values):
        n = len(values)
        if n < 2: return [0]*n
        mean = sum(values)/n
        std = math.sqrt(sum((v-mean)**2 for v in values)/n) or 1
        return [round((v-mean)/std, 4) for v in values]

    def fill_missing(self, values, strategy="mean"):
        clean = [v for v in values if v is not None]
        if not clean: return values
        fill = {"mean":sum(clean)/len(clean),"median":sorted(clean)[len(clean)//2],"zero":0}[strategy]
        return [v if v is not None else round(fill,2) for v in values]

    def encode_categorical(self, values):
        unique = list(set(values))
        return {"encoded":[[1 if v==u else 0 for u in unique] for v in values],"categories":unique}

if __name__ == "__main__":
    dp = DataPrepKit()
    print("Normalize:", dp.normalize_numeric([10,20,30,40,50]))
    print("Standardize:", dp.standardize([10,20,30,40,50]))
    print("Clean:", dp.clean_text("<b>Hello</b> Visit https://x.com"))
    print("Encode:", dp.encode_categorical(["cat","dog","cat","bird"]))
