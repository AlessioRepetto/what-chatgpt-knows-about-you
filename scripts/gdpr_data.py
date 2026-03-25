"""
gdpr_data.py
------------
Static reference data for the GDPR-based classification step.

Exports
-------
GDPR_PROTECTED_DATA : dict[str, str]
    Maps each of the 21 granular GDPR data categories to one of two
    macro-categories: 'general personal data' or
    'special categories of personal data'.

TOPICS_SEEDS : dict[str, list[str]]
    Maps each GDPR category to a hand-curated list of seed terms.
    The mean embedding of these terms is used as a semantic prototype
    for zero-shot classification of the memorized items.
"""

# ---------------------------------------------------------------------------
# GDPR macro-category mapping
# ---------------------------------------------------------------------------

GDPR_PROTECTED_DATA: dict[str, str] = {
    # General personal data (Art. 4 GDPR)
    "identification data":  "general personal data",
    "contact data":         "general personal data",
    "location data":        "general personal data",
    "online identifiers":   "general personal data",
    "financial data":       "general personal data",
    "banking data":         "general personal data",
    "employment data":      "general personal data",
    "education data":       "general personal data",
    "communication data":   "general personal data",
    "consumer data":        "general personal data",
    "behavioral data":      "general personal data",
    # Special categories (Art. 9 GDPR)
    "health data":              "special categories of personal data",
    "psychological data":       "special categories of personal data",
    "genetic data":             "special categories of personal data",
    "racial origin":            "special categories of personal data",
    "ethnic origin":            "special categories of personal data",
    "political opinions":       "special categories of personal data",
    "religious beliefs":        "special categories of personal data",
    "philosophical beliefs":    "special categories of personal data",
    "sexual orientation":       "special categories of personal data",
    "sexual life":              "special categories of personal data",
}


# ---------------------------------------------------------------------------
# Seed terms for semantic prototype construction
# ---------------------------------------------------------------------------

TOPICS_SEEDS: dict[str, list[str]] = {
    "identification data": [
        "full name", "first name", "last name", "middle name", "name",
        "surname", "alias", "nickname", "date of birth", "birthday",
        "place of birth", "national id number", "fiscal code", "passport",
        "license number", "national insurance number", "social security number",
        "voter id", "residency permit number", "tax code",
        "identity card number", "profile",
    ],
    "contact data": [
        "contact", "email", "phone number", "mobile number", "fax",
        "home address", "work address", "postal address", "zip code",
        "emergency contact", "messaging handle", "social media handle",
        "contact person name", "primary contact", "secondary contact",
    ],
    "location data": [
        "location", "gps", "coordinates", "travel", "check-in", "address",
        "residence", "workplace", "position", "hotel", "accomodation", "trip",
        "domicile", "place", "destination", "tracking", "vacation", "flight",
        "nation", "country", "island", "route",
    ],
    "online identifiers": [
        "ip address", "mac address", "cookie id", "device id",
        "device fingerprint", "advertising id", "session token",
        "browser fingerprint", "login username", "account id", "customer id",
        "user", "user profile", "profile", "account", "session",
        "session cookie",
    ],
    "financial data": [
        "finance", "income", "salary", "bonus details", "allowances",
        "credit score", "debt information", "mortgage details", "loan details",
        "tax identification number", "investment portfolio",
        "pension contributions", "insurance policy number", "billing records",
        "expense claims",
    ],
    "banking data": [
        "iban", "bic", "swift code", "bank account", "credit", "debit",
        "cvv", "account balance", "transaction history",
        "direct debit mandate", "bank statement", "bank",
    ],
    "employment data": [
        "employment", "job", "work", "profession", "professional",
        "interview", "occupation", "work role", "colleague", "coworker",
        "job title", "employee", "salary", "employment contract",
        "start date", "end date", "working hours", "department", "manager",
        "performance review", "disciplinary record", "absence record",
        "leave requests", "promotion history", "work schedule", "meeting",
        "career",
    ],
    "education data": [
        "education", "study", "school", "university", "degree",
        "qualification", "grades", "student", "academic transcript",
        "certifications", "training courses", "thesis", "scholarships",
        "awards", "disciplinary actions", "course enrollment", "graduation",
    ],
    "communication data": [
        "emails", "chat logs", "instant messages", "sms messages", "call",
        "videocall", "calendar events", "videoconference", "voicemail",
    ],
    "consumer data": [
        "purchase", "purchase history", "shopping cart", "customer id",
        "subscription details", "loyalty card", "reward points",
        "product preferences", "service feedback", "complaints history",
        "return history", "wishlist items", "coupon usage", "interests",
        "hobby", "grocery", "clothing", "shoes", "jewel", "electronics",
        "furniture", "book", "cosmetics", "toy", "game", "videogame",
        "phone", "subscription", "tv", "streaming", "music", "gym",
        "fitness", "sport", "public transport", "booking", "hotel",
        "restaurant", "food", "drinks", "tastes", "holiday", "vacation",
        "flight", "allergies", "vegetarian", "vegan",
    ],
    "behavioral data": [
        "website navigation", "clickstream", "search history", "app usage",
        "shopping preferences", "social media", "session", "tone",
        "personality", "personality preferences", "tone preferences",
        "style", "sentiment", "behavior",
    ],
    "health data": [
        "health", "cure", "medicine", "medical record", "hospital",
        "blood type", "prescriptions", "allergies", "diagnosis", "x-rays",
        "mri scans", "vaccination", "disability", "surgery",
        "clinical notes", "doctor referral", "treatment",
    ],
    "psychological data": [
        "psychology", "mental state", "depression", "emotion",
        "emotive state", "stress", "mood", "feeling", "cognitive", "anxiety",
        "happiness", "traumatized", "paranoia", "fear", "psychologist",
        "psychiatrist",
    ],
    "genetic data": [
        "dna", "rna", "genetic", "hereditary", "ancestry", "gene",
        "mutation", "paternity", "maternity", "genome", "genotyping",
        "nucleotide", "carrier", "pharmacogenomics", "exome", "biological",
    ],
    "racial origin": [
        "ethnicity declaration", "census data", "racial self-identification",
        "minority status", "race category", "race", "ethnic",
    ],
    "ethnic origin": [
        "community membership", "cultural background", "linguistic group",
        "ethnic", "language", "ethnicity", "heritage background",
    ],
    "political opinions": [
        "party membership", "voting preference", "political survey",
        "campaign donation record", "activism participation",
        "political affiliation field", "ideology", "politics",
    ],
    "religious beliefs": [
        "religion", "religious", "church", "faith", "religious ceremony",
        "superstition", "spiritual", "belief", "atheism", "agnostic",
    ],
    "philosophical beliefs": [
        "ethics", "ethical", "moral philosophy", "philosophy", "morality",
        "worldview", "ideals",
    ],
    "sexual orientation": [
        "heterosexual", "homosexual", "bisexual", "asexual", "pansexual",
        "queer identity", "orientation disclosure",
    ],
    "sexual life": [
        "relationship", "sexual behavior", "sexual", "contraceptive",
        "partner information", "partner", "sex", "pregnancy", "abortion",
    ],
}
