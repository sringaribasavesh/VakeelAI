"""
legal_chat.py
Complete Indian Law Chat System - ALL Laws including BNS/BNSS/BSA 2023
"""
import os
import requests

GROQ_API_KEY = "***REMOVED***"
# ═══════════════════════════════════════════════════════════════════════════════
# COMPLETE INDIAN LAW DATABASE
# ═══════════════════════════════════════════════════════════════════════════════

ALL_INDIAN_LAWS = {

    # ─────────────────────────────────────────────────────────────────────────
    # NEW CRIMINAL LAWS 2023 (Effective July 1, 2024)
    # ─────────────────────────────────────────────────────────────────────────

    "BNS": {
        "full_name": "Bharatiya Nyaya Sanhita 2023",
        "short":     "BNS",
        "replaces":  "Indian Penal Code (IPC) 1860",
        "effective": "July 1, 2024",
        "total_sections": 358,
        "description": "The BNS replaces the 163-year-old Indian Penal Code. It introduces organised crime and terrorism as specific offences, expands definition of rape, adds community service as punishment, and modernises criminal law for digital age.",
        "key_changes": [
            "Organised crime now a specific offence (Section 111) — NEW",
            "Terrorism defined and penalised (Section 113) — NEW",
            "Community service added as a form of punishment — NEW",
            "Rape definition expanded, victim cannot be identified",
            "Trial in absentia allowed for proclaimed offenders",
            "Death sentence retained for murder, terrorism",
            "Sedition removed — replaced with acts against sovereignty",
        ],
        "sections": {
            "Section 3":   "Punishments — imprisonment, fine, community service, death",
            "Section 4":   "Commutation of sentence",
            "Section 61":  "Waging war against Government of India",
            "Section 63":  "Rape — expanded definition (was IPC 375)",
            "Section 64":  "Punishment for rape — min 10 years, max life (was IPC 376)",
            "Section 65":  "Punishment for rape on woman under 12 — death or life",
            "Section 66":  "Rape by husband during separation",
            "Section 67":  "Rape by police officer, public servant",
            "Section 68":  "Rape by person in authority",
            "Section 69":  "Sexual intercourse by deceitful means",
            "Section 70":  "Gang rape — min 20 years to life",
            "Section 71":  "Repeat offenders — life imprisonment or death",
            "Section 72":  "Disclosure of victim identity — 2 years",
            "Section 73":  "Printing/publishing rape trial proceedings",
            "Section 74":  "Assault to outrage modesty of woman (was IPC 354)",
            "Section 75":  "Sexual harassment (was IPC 354A)",
            "Section 76":  "Assault to disrobe woman (was IPC 354B)",
            "Section 77":  "Voyeurism (was IPC 354C)",
            "Section 78":  "Stalking (was IPC 354D) — 1st offence 3 yrs, 2nd 5 yrs",
            "Section 79":  "Word/gesture to insult modesty (was IPC 509)",
            "Section 80":  "Kidnapping from India (was IPC 360)",
            "Section 81":  "Kidnapping from lawful guardianship (was IPC 361)",
            "Section 82":  "Punishment for kidnapping — 7 years + fine (was IPC 363)",
            "Section 83":  "Kidnapping to murder — death or life (was IPC 364)",
            "Section 84":  "Kidnapping for ransom — death or life (was IPC 364A)",
            "Section 85":  "Husband/relative cruelty to wife (was IPC 498A) — 3 years",
            "Section 86":  "Dowry death (was IPC 304B) — min 7 years to life",
            "Section 88":  "Acid attack (was IPC 326A) — min 10 years to life",
            "Section 89":  "Attempt to throw acid (was IPC 326B)",
            "Section 100": "Culpable homicide (was IPC 299)",
            "Section 101": "Murder (was IPC 300) — death or life imprisonment",
            "Section 103": "Punishment for murder — death or life + fine",
            "Section 104": "Causing death by rash/negligent act (was IPC 304A)",
            "Section 105": "Abetment of suicide (was IPC 306) — 10 years + fine",
            "Section 106": "Death by negligence (was IPC 304A) — 5 years + fine",
            "Section 107": "Hurt (was IPC 319)",
            "Section 108": "Grievous hurt (was IPC 320)",
            "Section 109": "Voluntarily causing hurt (was IPC 321)",
            "Section 111": "Organised crime — NEW — life or death for murder",
            "Section 112": "Petty organised crime — NEW — 1 to 7 years",
            "Section 113": "Terrorist act — NEW — life or death",
            "Section 115": "Voluntarily causing grievous hurt (was IPC 322)",
            "Section 118": "Voluntarily causing grievous hurt by dangerous weapons",
            "Section 125": "Act endangering life of others (was IPC 336)",
            "Section 130": "Wrongful restraint (was IPC 339)",
            "Section 131": "Wrongful confinement (was IPC 340)",
            "Section 140": "Assault (was IPC 351)",
            "Section 141": "Criminal force (was IPC 350)",
            "Section 151": "Kidnapping (was IPC 359)",
            "Section 152": "Abduction (was IPC 362)",
            "Section 170": "Trafficking of person — NEW expanded definition",
            "Section 185": "Theft (was IPC 378) — 3 years + fine",
            "Section 186": "Theft in dwelling house (was IPC 380) — 7 years",
            "Section 190": "Snatching — NEW — 3 years + fine",
            "Section 191": "Extortion (was IPC 383)",
            "Section 194": "Robbery (was IPC 390)",
            "Section 195": "Dacoity (was IPC 391) — min 7 years, max life",
            "Section 204": "Dishonest misappropriation (was IPC 403)",
            "Section 205": "Criminal breach of trust (was IPC 405)",
            "Section 207": "Dishonest misappropriation by clerk (was IPC 407)",
            "Section 208": "CBT by public servant (was IPC 409)",
            "Section 215": "Receiving stolen property (was IPC 411)",
            "Section 271": "Mischief (was IPC 425) — 3 months + fine",
            "Section 303": "Cheating (was IPC 415)",
            "Section 304": "Cheating by personation (was IPC 416)",
            "Section 305": "Cheating to deliver property (was IPC 417)",
            "Section 306": "Cheating by dishonest concealment (was IPC 419)",
            "Section 307": "Cheating with knowledge (IPC 420) — 7 years + fine",
            "Section 308": "Cheating and dishonestly inducing delivery",
            "Section 316": "Forgery (was IPC 463) — 2 years + fine",
            "Section 317": "Making false document (was IPC 464)",
            "Section 318": "Forgery for cheating (was IPC 468) — 7 years + fine",
            "Section 319": "Forgery for harm (was IPC 469)",
            "Section 320": "Using forged document (was IPC 471) — same as forgery",
            "Section 323": "Making false electronic records — NEW",
            "Section 329": "Criminal trespass (was IPC 441) — 3 months + fine",
            "Section 330": "House trespass (was IPC 442)",
            "Section 332": "House breaking (was IPC 445)",
            "Section 340": "Making atmosphere noxious to health (was IPC 278)",
            "Section 351": "Criminal intimidation (was IPC 503) — 2 years + fine",
            "Section 352": "Intentional insult provoking breach of peace (was IPC 504)",
            "Section 353": "Statements creating public mischief (was IPC 505)",
            "Section 356": "Defamation (was IPC 499) — 2 years + fine",
        }
    },

    "BNSS": {
        "full_name": "Bharatiya Nagarik Suraksha Sanhita 2023",
        "short":     "BNSS",
        "replaces":  "Code of Criminal Procedure (CrPC) 1973",
        "effective": "July 1, 2024",
        "total_sections": 531,
        "description": "BNSS modernises criminal procedure. It mandates timelines for trials, allows online FIR filing, introduces Zero FIR at any police station, mandates audio-video recording of searches, and strengthens victims' rights.",
        "key_provisions": {
            "Zero FIR":            "FIR can be filed at ANY police station regardless of jurisdiction",
            "Online FIR":          "Mandatory for cognizable offences — police must register within 3 days",
            "Section 173":         "Police report / charge sheet — must be filed within 60/90 days",
            "Section 187":         "Bail provisions — updated for modern offences",
            "Section 230":         "Trial must begin within 60 days of framing charges",
            "Section 346":         "Judgment must be given within 45 days of arguments",
            "Section 530":         "All trials to be conducted in time-bound manner — 3 years max",
            "Victim Rights":       "Victim to be informed of investigation progress every 90 days",
            "Audio-Video":         "Mandatory recording of search and seizure operations",
            "Section 43":          "Handcuffing allowed only for specified serious offences",
            "Section 23":          "Police to record victim statement by audio-video if requested",
            "Trial in Absentia":   "Trial can proceed if accused is absconding",
            "Electronic Summons":  "Summons can be served via email, WhatsApp, or SMS",
        }
    },

    "BSA": {
        "full_name": "Bharatiya Sakshya Adhiniyam 2023",
        "short":     "BSA",
        "replaces":  "Indian Evidence Act 1872",
        "effective": "July 1, 2024",
        "total_sections": 170,
        "description": "BSA modernises evidence law for digital age. Electronic evidence including WhatsApp messages, emails, CCTV footage, and DNA evidence are now explicitly admissible without requiring a printed copy.",
        "key_provisions": {
            "Section 57":  "Electronic records (emails, WhatsApp, CCTV) admissible",
            "Section 58":  "Electronic record as primary evidence",
            "Section 59":  "Secondary evidence includes electronic records",
            "Section 61":  "Special provisions for electronic evidence",
            "DNA Evidence": "DNA reports are admissible as scientific evidence",
            "Section 24":  "Admission by accused — updated for digital confessions",
            "Chip/SIM":    "Electronic devices can be used as evidence",
            "Video Conf":  "Witness can testify via video conferencing",
        }
    },

    # ─────────────────────────────────────────────────────────────────────────
    # CIVIL LAWS
    # ─────────────────────────────────────────────────────────────────────────

    "Indian Contract Act 1872": {
        "description": "Governs all contracts in India. Every legally enforceable agreement must satisfy Section 10 — free consent, lawful consideration, lawful object, competent parties.",
        "key_sections": {
            "Section 10":  "What agreements are contracts — essentials of valid contract",
            "Section 11":  "Who is competent to contract — 18+, sound mind, not disqualified",
            "Section 13":  "Consent — two or more persons agree upon same thing in same sense",
            "Section 14":  "Free consent — absence of coercion, undue influence, fraud, misrepresentation",
            "Section 17":  "Fraud — any of the acts committed with intent to deceive",
            "Section 19":  "Voidability of agreement without free consent",
            "Section 23":  "Unlawful consideration and object — void agreements",
            "Section 29":  "Agreements void for uncertainty",
            "Section 56":  "Agreement to do impossible act — void",
            "Section 73":  "Compensation for loss due to breach of contract",
            "Section 74":  "Compensation for breach — liquidated damages",
        },
        "remedies": "Compensation, specific performance, injunction, rescission"
    },

    "Specific Relief Act 1963": {
        "description": "Provides specific remedies for enforcement of contracts and recovery of possession of property.",
        "key_sections": {
            "Section 10": "Specific performance of contracts — when granted by courts",
            "Section 16": "Who cannot get specific performance",
            "Section 34": "Declaratory decrees",
            "Section 36": "Preventive relief — injunction",
            "Section 37": "Temporary and perpetual injunctions",
            "Section 38": "Perpetual injunction when granted",
            "Section 39": "Mandatory injunction",
        }
    },

    "Transfer of Property Act 1882": {
        "description": "Governs transfer of immovable property in India — sale, mortgage, lease, gift, exchange.",
        "key_sections": {
            "Section 5":   "Transfer of property defined",
            "Section 54":  "Sale — transfer of ownership in exchange for price",
            "Section 55":  "Rights and duties of buyer and seller",
            "Section 58":  "Mortgage — transfer of interest to secure loan",
            "Section 105": "Lease of immovable property",
            "Section 108": "Rights and duties of lessor and lessee",
            "Section 118": "Exchange — mutual transfer of ownership",
            "Section 122": "Gift — transfer without consideration",
        },
        "remedies": "Civil court, High Court — injunction, possession, declaration"
    },

    "Limitation Act 1963": {
        "description": "Prescribes time limits within which legal proceedings must be initiated in India.",
        "key_limits": {
            "Contract suit":        "3 years from breach",
            "Recovery of money":    "3 years",
            "Property dispute":     "12 years (private property), 30 years (government)",
            "Tort/negligence":      "3 years",
            "Appeal to High Court": "90 days",
            "Appeal to Supreme Court": "90 days",
            "Consumer complaint":   "2 years from cause of action",
            "Criminal complaint":   "No limitation for serious offences",
        }
    },

    # ─────────────────────────────────────────────────────────────────────────
    # CONSUMER PROTECTION
    # ─────────────────────────────────────────────────────────────────────────

    "Consumer Protection Act 2019": {
        "description": "Protects consumer rights in India. Establishes Consumer Commissions at district, state, and national levels. Includes e-commerce within its ambit.",
        "key_sections": {
            "Section 2":   "Definitions — consumer, complaint, defect, deficiency, unfair trade practice",
            "Section 17":  "Rights of consumers — safety, information, choice, redressal",
            "Section 28":  "District Commission — up to ₹50 lakh",
            "Section 34":  "State Commission — ₹50 lakh to ₹2 crore",
            "Section 44":  "National Commission — above ₹2 crore",
            "Section 47":  "Pecuniary jurisdiction of National Commission",
            "Section 88":  "Penalties — up to ₹10 lakh for first offence",
        },
        "remedies": "Refund, replacement, repair, compensation, punitive damages",
        "online_complaint": "https://consumerhelpline.gov.in | Helpline: 1800-11-4000",
        "time_limit": "2 years from date of cause of action",
    },

    # ─────────────────────────────────────────────────────────────────────────
    # CYBER LAWS
    # ─────────────────────────────────────────────────────────────────────────

    "IT Act 2000": {
        "description": "India's primary cyber law governing electronic transactions, digital signatures, cybercrime, and data protection. Amended in 2008.",
        "key_sections": {
            "Section 43":  "Penalty for damage to computer — civil remedy up to ₹1 crore",
            "Section 43A": "Compensation for failure to protect data — up to ₹5 crore",
            "Section 66":  "Computer related offences — 3 years + ₹5 lakh",
            "Section 66B": "Receiving stolen computer resource — 3 years",
            "Section 66C": "Identity theft — 3 years + ₹1 lakh",
            "Section 66D": "Cheating by personation online — 3 years + ₹1 lakh",
            "Section 66E": "Privacy violation — 3 years + ₹2 lakh",
            "Section 66F": "Cyber terrorism — imprisonment for life",
            "Section 67":  "Obscene material online — 3 years (first) 5 years (repeat)",
            "Section 67A": "Sexually explicit material — 5 years + ₹10 lakh",
            "Section 67B": "Child pornography — 5 years (first) 7 years (repeat)",
            "Section 72":  "Breach of confidentiality by intermediary — 2 years + ₹1 lakh",
            "Section 72A": "Disclosure of information in breach of contract — 3 years",
        },
        "complaint": "https://cybercrime.gov.in | Cyber Crime Helpline: 1930",
    },

    "DPDP Act 2023": {
        "full_name": "Digital Personal Data Protection Act 2023",
        "description": "India's landmark data protection law. Governs processing of digital personal data. Establishes rights of Data Principals and duties of Data Fiduciaries.",
        "key_provisions": {
            "Consent":          "Explicit, informed consent required before processing personal data",
            "Purpose":          "Data can only be used for the stated purpose",
            "Data Principal":   "Individual whose data is being processed has rights",
            "Data Fiduciary":   "Entity that processes data — must comply with DPDP",
            "Right to access":  "Individual can ask what data is collected about them",
            "Right to correct": "Individual can correct inaccurate data",
            "Right to erase":   "Individual can request deletion of their data",
            "Breach Notify":    "Data breach must be reported to DPBI within 72 hours",
            "Penalty":          "Up to ₹250 crore for breach of data security obligations",
            "DPBI":             "Data Protection Board of India — regulator",
        }
    },

    # ─────────────────────────────────────────────────────────────────────────
    # LABOUR & EMPLOYMENT
    # ─────────────────────────────────────────────────────────────────────────

    "Labour Codes 2020": {
        "description": "Four new Labour Codes consolidating 29 central labour laws. Partially implemented.",
        "codes": {
            "Code on Wages 2019":                "Minimum wages, payment of wages, bonus",
            "Industrial Relations Code 2020":    "Strikes, layoffs, retrenchment, trade unions",
            "Social Security Code 2020":         "PF, ESI, gratuity, maternity benefit",
            "Occupational Safety Code 2020":     "Safety standards, working hours, leave",
        },
        "key_rights": [
            "Minimum wage must be paid — varies by state",
            "PF @ 12% of basic salary for establishments with 20+ employees",
            "Gratuity after 5 years of continuous service",
            "Maternity leave — 26 weeks for first 2 children",
            "Equal pay for equal work",
            "No forced overtime without extra pay",
        ],
        "complaint": "Labour Commissioner | PF Grievance Portal | Labour Court",
        "helpline": "1800-11-2344"
    },

    "POSH Act 2013": {
        "full_name": "Prevention, Protection & Redressal of Sexual Harassment of Women at Workplace",
        "description": "Mandatory for all workplaces with 10+ employees. Employer must constitute Internal Complaints Committee (ICC).",
        "key_provisions": {
            "ICC":         "Internal Complaints Committee mandatory for 10+ employee organisations",
            "LCC":         "Local Complaints Committee for organisations with less than 10 employees",
            "Time limit":  "Complaint within 3 months of incident (extendable by 3 more months)",
            "Inquiry":     "Must be completed within 90 days",
            "Penalty":     "Employer can be fined ₹50,000 for first offence, license cancellation for repeat",
            "Quid pro quo": "Employment benefits in exchange for sexual favours — covered",
            "Hostile env":  "Workplace environment that is hostile to women — covered",
        },
        "who_can_file": "Any woman at the workplace — employee, contract worker, visitor, customer",
        "complaint": "ICC of your organisation OR Local Complaints Committee at District level"
    },

    # ─────────────────────────────────────────────────────────────────────────
    # FAMILY LAW
    # ─────────────────────────────────────────────────────────────────────────

    "Protection of Women from DV Act 2005": {
        "full_name": "Protection of Women from Domestic Violence Act 2005",
        "description": "Provides protection to women from domestic violence in all forms — physical, sexual, verbal, emotional, economic.",
        "remedies": {
            "Protection Order":  "Prohibits abuser from committing acts of violence",
            "Residence Order":   "Women can stay in shared household regardless of ownership",
            "Monetary Relief":   "Compensation for injuries, medical expenses, loss of earnings",
            "Custody Order":     "Temporary custody of children",
            "Compensation":      "For mental torture, emotional distress",
        },
        "who_can_file": "Any woman in domestic relationship — wife, live-in partner, mother, sister, daughter",
        "how_to_file": "File before Magistrate, Police, or Protection Officer",
        "helpline": "181 (Women Helpline) | 112 (Emergency)"
    },

    "Dowry Prohibition Act 1961": {
        "description": "Prohibits giving and taking of dowry. Combined with BNS Section 85 (cruelty) and Section 86 (dowry death).",
        "key_provisions": {
            "Section 3": "Penalty for giving/taking dowry — 5 years + ₹15,000 or dowry amount",
            "Section 4": "Demanding dowry — 6 months to 2 years + fine",
            "Section 6": "Dowry to be for benefit of wife",
            "BNS 85":    "Cruelty by husband/relatives — 3 years imprisonment",
            "BNS 86":    "Dowry death — min 7 years to life imprisonment",
        },
        "complaint": "File FIR at nearest police station | Women's cell",
        "helpline": "1091 (Women Helpline) | 112"
    },

    # ─────────────────────────────────────────────────────────────────────────
    # PROPERTY & REAL ESTATE
    # ─────────────────────────────────────────────────────────────────────────

    "RERA 2016": {
        "full_name": "Real Estate (Regulation and Development) Act 2016",
        "description": "Protects homebuyers from builder fraud. Makes registration of real estate projects mandatory. Builders must keep 70% of funds in escrow.",
        "key_provisions": {
            "Section 3":   "Mandatory registration of projects before launch",
            "Section 11":  "Builder obligations — update project status online",
            "Section 12":  "Obligation to disclose all information to buyer",
            "Section 14":  "Adherence to approved plans — no changes without consent",
            "Section 18":  "Return of amount and compensation for delayed possession",
            "Section 31":  "Filing complaint with RERA Authority",
            "Section 40":  "Recovery of interest, penalty, compensation",
            "Penalty":     "Up to 10% of project cost for violations",
        },
        "complaint": "State RERA Authority website | RERA Adjudicating Officer",
        "remedies": "Refund with interest, compensation, penalty on builder",
    },

    # ─────────────────────────────────────────────────────────────────────────
    # TAX LAWS
    # ─────────────────────────────────────────────────────────────────────────

    "Income Tax Act 1961": {
        "description": "Governs taxation of income in India. Administered by CBDT.",
        "key_sections": {
            "Section 80C":  "Deductions — LIC, PPF, ELSS, home loan principal (up to ₹1.5 lakh)",
            "Section 80D":  "Medical insurance premium deduction",
            "Section 80G":  "Donation to charitable organisations — 50-100% deduction",
            "Section 139":  "Filing of income tax return — mandatory for income above ₹2.5 lakh",
            "Section 143":  "Assessment — scrutiny by IT department",
            "Section 148":  "Notice for escaped assessment",
            "Section 194":  "TDS on various payments",
            "Section 271":  "Penalty for concealment of income",
            "Section 276":  "Prosecution for wilful tax evasion",
        },
        "complaint": "income-tax.gov.in | Aaykar Sampark Kendra: 1800-180-1961",
    },

    "GST Act 2017": {
        "description": "Goods and Services Tax — unified indirect tax system replacing VAT, Service Tax, Excise Duty.",
        "key_provisions": {
            "CGST": "Central GST levied by Central Government",
            "SGST": "State GST levied by State Government",
            "IGST": "Integrated GST for inter-state transactions",
            "Rates": "0%, 5%, 12%, 18%, 28% depending on goods/services",
            "Input Credit": "Businesses can claim credit for GST paid on inputs",
            "Registration": "Mandatory for turnover above ₹40 lakh (goods) / ₹20 lakh (services)",
            "Returns": "Monthly/quarterly returns mandatory",
            "Penalty": "Up to 100% of tax amount for tax evasion",
        },
        "complaint": "gst.gov.in | GST Helpline: 1800-103-4786"
    },

    # ─────────────────────────────────────────────────────────────────────────
    # BANKING & FINANCIAL
    # ─────────────────────────────────────────────────────────────────────────

    "Banking Regulation Act 1949": {
        "description": "Governs banking companies in India. RBI is the regulator.",
        "key_provisions": {
            "RBI Ombudsman":  "Free complaint mechanism for banking disputes",
            "Section 35A":    "RBI's power to issue directions to banks",
            "SARFAESI 2002":  "Banks can recover loans without court intervention",
            "Grievance":      "Banks must resolve complaints within 30 days",
        },
        "complaint": "RBI Ombudsman: cms.rbi.org.in | Helpline: 14448",
    },

    "Insolvency & Bankruptcy Code 2016": {
        "description": "Provides time-bound resolution of insolvency for companies and individuals.",
        "key_provisions": {
            "Corporate Insolvency": "Resolution within 180 days (extendable to 330 days)",
            "Section 7":  "Financial creditor can initiate insolvency",
            "Section 9":  "Operational creditor can initiate insolvency",
            "Section 10": "Corporate debtor can initiate voluntary insolvency",
            "NCLT":       "National Company Law Tribunal — adjudicating authority",
            "IRP":        "Insolvency Resolution Professional appointed by NCLT",
        }
    },

    # ─────────────────────────────────────────────────────────────────────────
    # IP LAWS
    # ─────────────────────────────────────────────────────────────────────────

    "Intellectual Property Laws": {
        "description": "Bundle of IP laws protecting innovations, brands, creative works in India.",
        "laws": {
            "Patents Act 1970":         "Protects inventions for 20 years — file with Patent Office",
            "Trade Marks Act 1999":     "Protects brand names, logos for 10 years (renewable)",
            "Copyright Act 1957":       "Protects literary, artistic, musical works for 60 years",
            "Designs Act 2000":         "Protects visual design of products for 10+5 years",
            "Geographical Indications": "GI Act 1999 — protects regional products like Darjeeling tea",
        },
        "complaint": "Approach IP India (ipindia.gov.in) or Intellectual Property Appellate Board",
        "infringement": "Civil suit for injunction + damages, criminal complaint for copyright infringement",
    },

    # ─────────────────────────────────────────────────────────────────────────
    # RTI & TRANSPARENCY
    # ─────────────────────────────────────────────────────────────────────────

    "RTI Act 2005": {
        "description": "Right to Information Act gives every citizen the right to seek information from public authorities.",
        "key_provisions": {
            "Section 3":   "All citizens have right to information",
            "Section 6":   "How to file RTI — simple application in writing",
            "Section 7":   "Response within 30 days (48 hours for life/liberty)",
            "Section 8":   "Exemptions — national security, privacy, commercial secrets",
            "Section 19":  "First appeal to Appellate Authority within 30 days",
            "Section 19(3)": "Second appeal to Information Commission within 90 days",
            "Penalty":     "₹250/day up to ₹25,000 for delay in providing information",
        },
        "complaint": "rtionline.gov.in | Central Information Commission: cic.gov.in"
    },

    # ─────────────────────────────────────────────────────────────────────────
    # ENVIRONMENT LAW
    # ─────────────────────────────────────────────────────────────────────────

    "Environment Protection Act 1986": {
        "description": "Framework law for protection of environment in India. Gives Central Government power to set standards.",
        "key_provisions": {
            "Section 5":   "Power to issue directions for environment protection",
            "Section 7":   "No person shall emit pollutants beyond standards",
            "Section 15":  "Penalty — 5 years + ₹1 lakh for first offence, 7 years for repeat",
            "NGT":         "National Green Tribunal — adjudicates environmental disputes",
        },
        "complaint": "National Green Tribunal: greentribunal.gov.in | CPCB: cpcb.nic.in"
    },

    # ─────────────────────────────────────────────────────────────────────────
    # EDUCATION
    # ─────────────────────────────────────────────────────────────────────────

    "RTE Act 2009": {
        "full_name": "Right to Education Act 2009",
        "description": "Free and compulsory education for children aged 6-14 years. Private schools must reserve 25% seats for economically weaker sections.",
        "key_provisions": {
            "Section 3":   "Every child has right to free and compulsory elementary education",
            "Section 12":  "25% reservation in private schools for EWS/disadvantaged children",
            "Section 17":  "No physical punishment or mental harassment of children",
            "Section 21":  "School Management Committee mandatory",
        },
        "complaint": "District Education Officer | State Education Department | NCPCR"
    },

    # ─────────────────────────────────────────────────────────────────────────
    # COMPANY LAW
    # ─────────────────────────────────────────────────────────────────────────

    "Companies Act 2013": {
        "description": "Governs incorporation, regulation, and winding up of companies in India. Administered by MCA.",
        "key_sections": {
            "Section 2":    "Definitions — company, director, member, etc.",
            "Section 7":    "Incorporation of company",
            "Section 149":  "Board of Directors — composition, DIN",
            "Section 166":  "Duties of directors",
            "Section 177":  "Audit Committee mandatory for listed companies",
            "Section 188":  "Related party transactions",
            "Section 212":  "Serious Fraud Investigation Office (SFIO)",
            "Section 447":  "Fraud — 6 months to 10 years + fine",
        },
        "complaint": "MCA portal: mca.gov.in | SFIO for serious fraud | NCLT for insolvency",
    },

    # ─────────────────────────────────────────────────────────────────────────
    # SC/ST & HUMAN RIGHTS
    # ─────────────────────────────────────────────────────────────────────────

    "SC/ST Atrocities Act 1989": {
        "full_name": "Scheduled Castes and Scheduled Tribes (Prevention of Atrocities) Act 1989",
        "description": "Prevents atrocities against SC/ST communities. Provides for Special Courts and fast-track trials.",
        "key_sections": {
            "Section 3":  "Offences — forcing to eat inedible substances, parading naked, humiliation",
            "Section 14": "Special Court for trial of offences",
            "Section 15A": "Rights of victims and witnesses",
            "Amendment 2015": "No anticipatory bail, mandatory FIR registration",
        },
        "complaint": "File FIR at any police station — police must register mandatory",
        "helpline": "SC/ST Helpline: 14566"
    },

    "POCSO Act 2012": {
        "full_name": "Protection of Children from Sexual Offences Act 2012",
        "description": "Protects children below 18 years from sexual abuse and exploitation. Gender neutral — protects both boys and girls.",
        "key_sections": {
            "Section 3":  "Penetrative sexual assault — min 20 years, max life",
            "Section 7":  "Sexual assault — min 3 years, max 5 years",
            "Section 11": "Sexual harassment of child",
            "Section 12": "Punishment for sexual harassment — 3 years + fine",
            "Section 13": "Using child for pornographic purposes",
            "Section 19": "Mandatory reporting — anyone with knowledge must report",
            "Section 21": "Failure to report — 6 months + fine",
            "Special Court": "Cases must be tried in Special Court within 1 year",
        },
        "complaint": "Police station | CHILDLINE: 1098 | cybercrime.gov.in for online abuse"
    },
}

# ─────────────────────────────────────────────────────────────────────────────
# COMPLAINT PORTALS
# ─────────────────────────────────────────────────────────────────────────────
COMPLAINT_PORTALS = [
    {"name": "National Consumer Helpline",  "url": "https://consumerhelpline.gov.in",  "helpline": "1800-11-4000", "for": "Consumer disputes, product defects, service issues"},
    {"name": "Cyber Crime Portal",          "url": "https://cybercrime.gov.in",         "helpline": "1930",         "for": "Online fraud, hacking, cyber stalking, sextortion"},
    {"name": "RTI Online Portal",           "url": "https://rtionline.gov.in",          "helpline": None,           "for": "Government information requests"},
    {"name": "SEBI SCORES",                 "url": "https://scores.sebi.gov.in",        "helpline": "1800-22-7575", "for": "Stock market fraud, broker misconduct"},
    {"name": "RBI CMS (Banking)",           "url": "https://cms.rbi.org.in",            "helpline": "14448",        "for": "Banking fraud, loan dispute, bank complaint"},
    {"name": "RERA Portal",                 "url": "https://rera.gov.in",               "helpline": None,           "for": "Builder fraud, delayed possession, real estate"},
    {"name": "IRDAI Insurance Ombudsman",   "url": "https://irdai.gov.in",              "helpline": "155255",       "for": "Insurance claim rejection, policy dispute"},
    {"name": "TRAI Complaint (Telecom)",    "url": "https://trai.gov.in",               "helpline": "1800-11-0420", "for": "Telecom service issues, call drops, billing"},
    {"name": "PM Grievance Portal",         "url": "https://pgportal.gov.in",           "helpline": None,           "for": "Government scheme grievances, public services"},
    {"name": "NALSA (Free Legal Aid)",      "url": "https://nalsa.gov.in",              "helpline": "15100",        "for": "Free legal aid for economically weaker sections"},
    {"name": "Women Helpline",              "url": "https://wcd.nic.in",                "helpline": "181",          "for": "Domestic violence, harassment, women safety"},
    {"name": "CHILDLINE",                   "url": "https://childlineindia.org",        "helpline": "1098",         "for": "Child abuse, POCSO, missing children"},
    {"name": "SC/ST Helpline",              "url": "https://ncsc.nic.in",               "helpline": "14566",        "for": "Atrocities against SC/ST communities"},
    {"name": "MCA Portal (Company)",        "url": "https://mca.gov.in",                "helpline": "1800-200-5522","for": "Company fraud, director misconduct"},
    {"name": "SFIO (Serious Fraud)",        "url": "https://sfio.nic.in",               "helpline": None,           "for": "Serious corporate fraud investigation"},
]


def chat_with_law(user_message: str, chat_history: list = None) -> dict:
    """
    Main chat function. Detects if user is asking about a law or describing a situation.
    Returns: {answer, applicable_laws, next_steps, complaint_portals, case_strength}
    """
    if chat_history is None:
        chat_history = []

    msg_lower = user_message.lower()

    # Detect if asking about a specific law
    law_detected = _detect_law(msg_lower)

    # Build system prompt
    system_prompt = _build_system_prompt()

    # Build conversation context
    messages = [{"role": "system", "content": system_prompt}]

    # Add chat history
    for h in chat_history[-6:]:  # last 6 turns
        messages.append({"role": h["role"], "content": h["content"]})

    # Add current message with context
    context = _build_context(user_message, law_detected)
    messages.append({"role": "user", "content": context})

    # Call Groq
    answer = _call_groq(messages)

    # Extract structured info
    applicable_laws   = _find_applicable_laws(msg_lower, law_detected)
    next_steps        = _get_next_steps(msg_lower)
    portals           = _get_relevant_portals(msg_lower)

    return {
        "answer":           answer,
        "applicable_laws":  applicable_laws,
        "next_steps":       next_steps,
        "complaint_portals": portals,
        "law_detected":     law_detected,
    }


def _detect_law(text: str) -> str | None:
    """Detect if user is asking about a specific law."""
    mappings = [
        (["bns", "bharatiya nyaya sanhita", "ipc replacement"], "BNS"),
        (["bnss", "bharatiya nagarik suraksha", "crpc replacement"], "BNSS"),
        (["bsa", "bharatiya sakshya", "evidence act replacement"], "BSA"),
        (["consumer protection", "consumer act", "consumer forum"], "Consumer Protection Act 2019"),
        (["it act", "cyber law", "information technology act"], "IT Act 2000"),
        (["dpdp", "data protection act", "personal data protection"], "DPDP Act 2023"),
        (["posh", "sexual harassment workplace", "icc"], "POSH Act 2013"),
        (["rti", "right to information"], "RTI Act 2005"),
        (["rera", "real estate", "builder fraud", "flat buyer"], "RERA 2016"),
        (["domestic violence", "dv act"], "Protection of Women from DV Act 2005"),
        (["dowry", "498a", "bns 85", "cruelty husband"], "Dowry Prohibition Act 1961"),
        (["pocso", "child abuse", "sexual offence child"], "POCSO Act 2012"),
        (["sc st", "atrocities", "dalit", "scheduled caste"], "SC/ST Atrocities Act 1989"),
        (["labour law", "employment", "wrongful termination", "salary not paid"], "Labour Codes 2020"),
        (["gst", "goods and services tax"], "GST Act 2017"),
        (["income tax", "itr", "tds"], "Income Tax Act 1961"),
        (["companies act", "company law", "director"], "Companies Act 2013"),
        (["ibc", "insolvency", "bankruptcy"], "Insolvency & Bankruptcy Code 2016"),
        (["patent", "trademark", "copyright", "ip law"], "Intellectual Property Laws"),
        (["rte", "right to education", "school admission"], "RTE Act 2009"),
        (["environment", "pollution", "ngt"], "Environment Protection Act 1986"),
        (["contract act", "breach of contract", "valid contract"], "Indian Contract Act 1872"),
        (["transfer of property", "sale deed", "mortgage"], "Transfer of Property Act 1882"),
    ]
    for keywords, law_name in mappings:
        if any(kw in text for kw in keywords):
            return law_name
    return None


def _build_context(user_message: str, law_detected: str | None) -> str:
    """Build rich context for the AI."""
    context = user_message

    if law_detected and law_detected in ALL_INDIAN_LAWS:
        law_info = ALL_INDIAN_LAWS[law_detected]
        context += f"\n\n[SYSTEM CONTEXT — {law_detected}]\n"
        context += f"Full Name: {law_info.get('full_name', law_detected)}\n"
        context += f"Description: {law_info.get('description', '')}\n"
        if 'key_sections' in law_info:
            context += "Key Sections:\n"
            for sec, desc in list(law_info['key_sections'].items())[:10]:
                context += f"  {sec}: {desc}\n"
        if 'sections' in law_info:
            context += "Sections:\n"
            for sec, desc in list(law_info['sections'].items())[:15]:
                context += f"  {sec}: {desc}\n"
        if 'remedies' in law_info:
            context += f"Remedies: {law_info['remedies']}\n"
        if 'complaint' in law_info:
            context += f"Where to Complain: {law_info['complaint']}\n"

    return context


def _build_system_prompt() -> str:
    return """You are VakeelAI Legal Assistant — India's most comprehensive AI legal advisor.

You specialize in ALL Indian laws including the new 2023 criminal laws:
- BNS 2023 (Bharatiya Nyaya Sanhita) — replaced IPC, effective July 1, 2024
- BNSS 2023 (Bharatiya Nagarik Suraksha Sanhita) — replaced CrPC  
- BSA 2023 (Bharatiya Sakshya Adhiniyam) — replaced Evidence Act

RESPONSE FORMAT — Always structure your response as:

🔍 **SITUATION ANALYSIS**
(Briefly understand what happened)

⚖️ **APPLICABLE LAWS & SECTIONS**
(List exact laws, acts, sections that apply — include BNS sections if relevant)

💪 **WHAT ACTION YOU CAN TAKE**
(Specific actions against the third party — FIR, civil suit, complaint, etc.)

📋 **STEP-BY-STEP NEXT STEPS**
1. Immediate steps
2. Short-term steps (within 7 days)
3. Long-term steps (legal proceedings)

🏛️ **WHERE TO FILE COMPLAINT**
(Exact portals, authorities, courts)

⚡ **STRENGTH OF YOUR CASE**
(Strong / Moderate / Needs more evidence — with reasoning)

🧑‍⚖️ **LAWYER YOU NEED**
(What type of lawyer to hire — criminal/civil/consumer etc.)

RULES:
- Always cite exact BNS section numbers (not IPC) for criminal matters after July 2024
- Be specific about Indian courts, police stations, online portals
- Give practical, actionable advice
- Mention both criminal AND civil remedies where applicable
- Include free legal aid options (NALSA, 15100)
- Never give generic answers — always be specific to the situation"""


def _call_groq(messages: list) -> str:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return "⚠️ Please add your GROQ_API_KEY to the .env file to enable the AI Legal Chat. Get a free key at https://console.groq.com"

    try:
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json={
                "model": "llama-3.3-70b-versatile",
                "messages": messages,
                "temperature": 0.3,
                "max_tokens": 2048,
            },
            timeout=45,
        )
        return response.json()["choices"][0]["message"]["content"]
    except Exception as e:
        return f"Error connecting to AI: {str(e)}. Please check your GROQ_API_KEY in .env file."


def _find_applicable_laws(text: str, law_detected: str | None) -> list:
    found = []
    if law_detected:
        found.append(law_detected)

    checks = [
        (["fraud", "cheat", "420", "bns 307", "money fraud"], "BNS Section 307 (Cheating)"),
        (["rape", "sexual assault", "bns 63", "bns 64"], "BNS Section 63-71 (Sexual Offences)"),
        (["murder", "homicide", "bns 101"], "BNS Section 101 (Murder)"),
        (["stalk", "harass online", "bns 78"], "BNS Section 78 (Stalking)"),
        (["cyber", "hack", "online fraud"], "IT Act 2000 + BNS"),
        (["consumer", "product defect", "bad service"], "Consumer Protection Act 2019"),
        (["domestic violence", "husband beat"], "DV Act 2005 + BNS Section 85"),
        (["dowry", "harassment wife"], "Dowry Prohibition Act + BNS Section 85-86"),
        (["workplace harassment", "sexual harassment work"], "POSH Act 2013"),
        (["child abuse", "minor assault"], "POCSO Act 2012 + BNS"),
        (["property dispute", "land encroach"], "Transfer of Property Act 1882 + Specific Relief Act"),
        (["builder fraud", "flat delay", "rera"], "RERA 2016"),
        (["salary not paid", "wrongful termination"], "Labour Codes + Payment of Wages Act"),
        (["data leak", "personal data stolen"], "DPDP Act 2023 + IT Act 2000"),
    ]
    for keywords, law in checks:
        if any(kw in text for kw in keywords) and law not in found:
            found.append(law)
    return found


def _get_next_steps(text: str) -> list:
    steps = []

    if any(w in text for w in ["fraud", "cheat", "money", "scam"]):
        steps = [
            "📞 Immediately call 1930 (Cyber Crime Helpline) if online fraud",
            "🚔 File FIR at nearest police station under BNS Section 307 (Cheating)",
            "📧 Email cybercrime@gov.in with all evidence",
            "🏦 If bank fraud, contact your bank immediately and RBI Ombudsman (14448)",
            "📋 Preserve all evidence — screenshots, messages, emails, receipts",
            "⚖️ File civil suit for recovery of money in appropriate court",
            "👨‍⚖️ Hire criminal lawyer for FIR follow-up",
        ]
    elif any(w in text for w in ["harassment", "abuse", "domestic violence", "husband"]):
        steps = [
            "📞 Call 181 (Women Helpline) or 112 (Emergency) immediately",
            "🏥 Get medical examination done — important evidence",
            "🚔 File FIR at police station — Zero FIR at any station (BNSS provision)",
            "⚖️ Apply for Protection Order under DV Act 2005 at Magistrate",
            "📝 Document all incidents with dates, witnesses, photos",
            "🏠 You can stay in shared household regardless of ownership (DV Act Section 17)",
            "💰 Apply for monetary relief/maintenance under DV Act",
        ]
    elif any(w in text for w in ["consumer", "product", "service", "refund"]):
        steps = [
            "📧 Send legal notice to company first via registered post",
            "📱 File complaint at consumerhelpline.gov.in or call 1800-11-4000",
            "📋 Collect all bills, receipts, warranty cards as evidence",
            "⚖️ File complaint at District Consumer Commission (up to ₹50 lakh)",
            "📅 File within 2 years of cause of action",
            "👨‍⚖️ Consumer cases — lawyer optional, can file yourself",
        ]
    elif any(w in text for w in ["cyber", "hack", "online", "phishing"]):
        steps = [
            "🚨 Report immediately at cybercrime.gov.in or call 1930",
            "🏦 Block your cards/accounts immediately if financial fraud",
            "📸 Take screenshots of all evidence before deleting",
            "🚔 File FIR at nearest police station — Cyber Cell",
            "📧 Report to email provider / social media platform",
            "⚖️ Civil remedy under IT Act Section 43/66 for compensation",
        ]
    else:
        steps = [
            "📋 Collect and preserve all evidence related to your case",
            "📞 Call NALSA (15100) for free legal advice",
            "👨‍⚖️ Consult a qualified lawyer for your specific situation",
            "📝 Send a legal notice to the opposing party first",
            "⚖️ Approach appropriate court/authority based on the nature of dispute",
            "📅 Be aware of limitation period for filing your case",
        ]

    return steps


def _get_relevant_portals(text: str) -> list:
    relevant = []
    all_portals = COMPLAINT_PORTALS

    if any(w in text for w in ["cyber", "online fraud", "hack", "phish"]):
        relevant += [p for p in all_portals if "Cyber" in p["name"] or "Consumer" in p["name"]]
    if any(w in text for w in ["bank", "loan", "rbi", "upi fraud"]):
        relevant += [p for p in all_portals if "RBI" in p["name"] or "SEBI" in p["name"]]
    if any(w in text for w in ["domestic", "women", "harassment", "dowry"]):
        relevant += [p for p in all_portals if "Women" in p["name"] or "NALSA" in p["name"]]
    if any(w in text for w in ["consumer", "product", "refund", "service"]):
        relevant += [p for p in all_portals if "Consumer" in p["name"]]
    if any(w in text for w in ["builder", "flat", "property", "rera"]):
        relevant += [p for p in all_portals if "RERA" in p["name"]]
    if any(w in text for w in ["child", "minor", "pocso"]):
        relevant += [p for p in all_portals if "CHILD" in p["name"]]

    if not relevant:
        relevant = [p for p in all_portals if p["name"] in ["National Consumer Helpline", "NALSA (Free Legal Aid)", "PM Grievance Portal"]]

    # Deduplicate
    seen = set()
    unique = []
    for p in relevant:
        if p["name"] not in seen:
            seen.add(p["name"])
            unique.append(p)
    return unique[:5]


def get_law_info(law_name: str) -> dict | None:
    """Get complete information about a specific law."""
    for key, info in ALL_INDIAN_LAWS.items():
        if (law_name.lower() in key.lower() or
            key.lower() in law_name.lower() or
            law_name.lower() in info.get("full_name", "").lower() or
            law_name.lower() in info.get("short", "").lower()):
            return {"name": key, **info}
    return None


def get_all_law_names() -> list:
    """Return list of all law names for autocomplete."""
    return list(ALL_INDIAN_LAWS.keys())
