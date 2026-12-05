
import streamlit as st
st.set_option("client.toolbarMode", "viewer")

# Page configuration
st.set_page_config(
    page_title="Internet Safety Academy",
    page_icon="🛡️",
    layout="wide"
)

# Custom website styling


st.markdown("""
<style>
    /* Main website background */
    .stApp {
        background-color: #F3F7FC;
        color: #172B4D;
    }

    /* All headings */
    h1, h2, h3, h4 {
        color: #102B50 !important;
        font-weight: 700 !important;
    }

    /* Regular text */
    p, label, li, .stMarkdown {
        color: #263B56 !important;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #E5EDF7;
    }

    [data-testid="stSidebar"] * {
        color: #172B4D !important;
    }

    /* Homepage hero section */
    .hero {
        background: linear-gradient(120deg, #153E75, #2675B8);
        padding: 55px 40px;
        border-radius: 18px;
        text-align: center;
        margin-bottom: 30px;
    }

    .hero h1, .hero p {
        color: #FFFFFF !important;
    }

    /* Lesson cards */
    .lesson-card {
        background-color: #FFFFFF;
        padding: 24px;
        border-radius: 14px;
        border: 1px solid #DCE5F1;
        min-height: 180px;
    }

    .lesson-card h3 {
        color: #153E75 !important;
    }

    .lesson-card p {
        color: #263B56 !important;
    }

    /* All buttons */
    .stButton > button {
        background-color: #2166AC !important;
        color: #FFFFFF !important;
        border: 1px solid #2166AC !important;
        border-radius: 8px;
        font-weight: 600;
    }

    .stButton > button:hover {
        background-color: #174A80 !important;
        color: #FFFFFF !important;
        border-color: #174A80 !important;
    }

    /* Radio button text */
    .stRadio label {
        color: #172B4D !important;
    }

    /* Alert messages: remove boxes but preserve all text */
    [data-testid="stAlert"],
    [data-testid="stAlert"] > div {
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
    }

    [data-testid="stAlert"] p,
    [data-testid="stAlert"] span,
    [data-testid="stAlert"] div {
        color: #172B4D !important;
    }
    
    /* Text input fields and feedback form */
    [data-testid="stTextInput"] input,
    [data-testid="stTextArea"] textarea,
    [data-testid="stSelectbox"] div[data-baseweb="select"] {
        background-color: #FFFFFF !important;
        color: #172B4D !important;
        border: 1px solid #AABBD0 !important;
    }

    /* Text typed into input fields */
    [data-testid="stTextInput"] input,
    [data-testid="stTextArea"] textarea {
        -webkit-text-fill-color: #172B4D !important;
        caret-color: #172B4D !important;
    }

    /* Placeholder text */
    [data-testid="stTextInput"] input::placeholder,
    [data-testid="stTextArea"] textarea::placeholder {
        color: #667B96 !important;
        opacity: 1 !important;
    }

</style>
""", unsafe_allow_html=True)




# Sidebar navigation
st.sidebar.title("🛡️ Internet Safety Academy")
st.sidebar.write("Your guide to staying safe online.")

page = st.sidebar.radio(
    "Navigate",
    [
        "Home",
        "Spot the Scam",
        "Password Protection",
        "Online Privacy",
        "Smart Online Decisions",
        "Digital Footprint",
        "Final Quiz",
        "Student Feedback"
    ]
)

# Homepage
if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>Internet Safety Academy</h1>
        <p>Learn to stay safe, smart, and responsible online.</p>
    </div>
    """, unsafe_allow_html=True)

    st.title("Welcome!")

    st.write("""
    The internet is an incredible place to learn, communicate,
    and explore. But knowing how to protect yourself online
    is an important skill.

    This academy will teach you how to recognize online
    dangers, protect your personal information, and make
    smarter decisions when using the internet.
    """)

    st.subheader("Explore the Academy")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="lesson-card">
            <h3>📧 Spot the Scam</h3>
            <p>Learn how to recognize suspicious emails,
            messages, and online scams.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="lesson-card">
            <h3>🔒 Password Protection</h3>
            <p>Discover how to create strong passwords
            and protect your accounts.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="lesson-card">
            <h3>🧠 Smart Online Decisions</h3>
            <p>Practice making safe decisions in
            everyday online situations.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="lesson-card">
            <h3>👤 Online Privacy</h3>
            <p>Understand what personal information
            should stay private.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="lesson-card">
            <h3>🌐 Digital Footprint</h3>
            <p>Learn how your online activity can
            leave a lasting impression.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="lesson-card">
            <h3>🏆 Final Knowledge Check</h3>
            <p>Test what you have learned throughout
            the academy.</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("Ready to get started?")

    st.write("Choose a lesson from the navigation menu on the left.")

    if st.button("Start Learning", type="primary"):
        st.info("Select 'Spot the Scam' in the left-hand menu to begin!")


elif page == "Spot the Scam":

    st.title("📧 Spot the Scam")
    st.write("Learn how to recognize suspicious emails and messages.")

    st.divider()

    st.subheader("Lesson 1: How to recognize a scam")

    st.write("""
    Scammers often send messages pretending to be trusted
    companies, organizations, or people.

    Their goal may be to trick you into sharing personal
    information, clicking suspicious links, or sending money.
    """)

    st.subheader("🚩 Five warning signs")

    warnings = [
        ("Urgent language", "Messages that pressure you to act immediately."),
        ("Suspicious links", "Links that lead to unfamiliar or unexpected websites."),
        ("Requests for private information", "Unexpected requests for passwords or personal details."),
        ("Unexpected attachments", "Files you weren't expecting to receive."),
        ("Strange sender addresses", "Email addresses that don't match the organization they claim to represent.")
    ]

    for title, description in warnings:
        with st.expander(title):
            st.write(description)

    st.divider()

    st.subheader("🕵️ Practice: Can you spot the scam?")

    st.write("Imagine you receive the following email:")

    st.markdown("""
    **From:** `security-alert@example-fake.com`

    **Subject:** URGENT! Your account will be closed!

    Hello,

    We noticed a problem with your account.
    You must verify your personal information immediately
    or your account will be permanently closed.

    Click the link below to prevent this from happening.

    Thank you,
    Account Security Team
    """)

    st.caption("This is a fictional example created for educational purposes.")

    st.write("**Question: What warning signs can you identify?**")

    answer = st.radio(
        "Choose the best answer:",
        [
            "The message uses urgent language and asks for personal information.",
            "The email has a friendly greeting.",
            "The message is safe because it mentions account security.",
            "There are no warning signs."
        ],
        index=None
    )

    if st.button("Check My Answer"):
        if answer is None:
            st.warning("Please select an answer first.")
        elif answer == "The message uses urgent language and asks for personal information.":
            st.success("Correct! Great job identifying the warning signs.")
            st.write("""
            **Why is this suspicious?**

            - It pressures you to act immediately.
            - It threatens to close your account.
            - It asks you to provide personal information.
            - The sender address is unfamiliar.

            **Remember:** Never use links in unexpected messages
            to verify your account. Instead, visit the official
            website or contact the organization through a
            trusted method.
            """)
        else:
            st.error("Not quite! Look carefully at the message again.")
            st.write("Hint: Pay attention to the urgency and what the sender is asking you to do.")


elif page == "Password Protection":
    st.title("🔐 Password Protection")
    st.write("Learn how to create strong passwords and keep your accounts safe.")

    st.divider()

    st.subheader("Lesson 1: What makes a password strong?")

    st.write("""
    Passwords help protect your online accounts from people who
    shouldn't have access to them.

    A strong password is difficult for someone else to guess.
    A weak password may use simple words, personal information,
    or predictable patterns.
    """)

    st.subheader("🛡️ Four ways to protect your passwords")

    tips = [
        ("Use long passwords", "Longer passwords or passphrases are generally harder to guess."),
        ("Make passwords unique", "Use a different password for each account. Reusing passwords can put multiple accounts at risk."),
        ("Avoid personal information", "Don't use things like your birthday, name, or school."),
        ("Use extra protection", "Turn on two-factor authentication when an account offers it.")
    ]

    for title, description in tips:
        with st.expander(title):
            st.write(description)

    st.divider()

    st.subheader("🧠 Practice: Which password is strongest?")

    st.write("""
    Imagine you're creating a password for a new account.
    Which of these fictional examples would be the strongest choice?
    """)

    answer = st.radio(
        "Choose the best answer:",
        [
            "password123",
            "MyName2010",
            "BlueTiger!River92Cloud",
            "12345678"
        ],
        index=None
    )

    if st.button("Check My Answer"):
        if answer is None:
            st.warning("Please select an answer first.")
        elif answer == "BlueTiger!River92Cloud":
            st.success("Correct! Great job!")
            st.write("""
            **Why is this the strongest example?**

            - It is longer than the other examples.
            - It combines multiple unrelated words.
            - It avoids obvious personal information.

            **Remember:** Never use a password shown in an
            example or share your real passwords with anyone.
            """)
        else:
            st.error("Not quite! Try looking for the longest and least predictable example.")
            st.write("Hint: Short passwords and common patterns are easier to guess.")


elif page == "Online Privacy":
    st.title("🔒 Online Privacy")
    st.write("Learn how to protect your personal information and stay safer online.")

    st.divider()

    # LESSON 1
    st.header("Lesson 1: Understanding Personal Information")

    st.write("""
    Every time you use the internet, you may share information about
    yourself. Some information is harmless to share, while other
    information should be kept private.

    **Personal information** is information that can identify you,
    describe you, or help someone learn more about you.
    """)

    st.subheader("What counts as personal information?")

    information = [
        ("Your full name", "Can help someone identify you."),
        ("Your home address", "Can reveal where you live."),
        ("Your phone number", "Can allow strangers to contact you."),
        ("Your school", "Can reveal where you spend part of your day."),
        ("Your birthday", "May help someone guess account security information."),
        ("Your passwords", "Can give someone access to your accounts."),
        ("Your location", "Can reveal where you are or where you regularly go.")
    ]

    for title, description in information:
        with st.expander(title):
            st.write(description)

    st.info("Important: Even small pieces of information can be combined to learn a lot about someone.")

    st.divider()

    # LESSON 2
    st.header("Lesson 2: Think Before You Share")

    st.write("""
    Photos, videos, comments, and posts can reveal more information
    than you might realize.

    Before posting something online, take a moment to consider
    what other people could learn from it.
    """)

    st.subheader("Examples of information you might accidentally share")

    sharing_examples = [
        ("Photos", "A picture might show your school name, house number, or other identifying details."),
        ("Videos", "Background details can reveal where you are or where you spend time."),
        ("Social media posts", "Posts about vacations or daily routines can reveal when you are away from home."),
        ("Comments", "Sharing personal details in public comments can expose information to strangers."),
        ("Online profiles", "A profile containing your full name, birthday, school, and location can reveal too much.")
    ]

    for title, description in sharing_examples:
        with st.expander(title):
            st.write(description)

    st.subheader("A good rule to remember")

    st.write("""
    Before sharing something, ask yourself:

    - Would I be comfortable with a stranger seeing this?
    - Does this reveal where I live, go to school, or spend time?
    - Could someone use this information to contact me?
    - Would I be comfortable with this being shared beyond my intended audience?

    If you're unsure, it's usually better not to post it.
    """)

    st.divider()

    # LESSON 3
    st.header("Lesson 3: App Permissions and Location Sharing")

    st.write("""
    Many apps ask for permission to access features on your device.
    These may include your camera, microphone, contacts, or location.

    Some permissions are necessary for an app to work. Others may
    not be needed for the features you actually use.
    """)

    st.subheader("Common app permissions")

    permissions = [
        ("📍 Location", "Allows an app to access information about where your device is."),
        ("📷 Camera", "Allows an app to take pictures or record video."),
        ("🎤 Microphone", "Allows an app to record audio."),
        ("👥 Contacts", "Allows an app to access people saved in your contacts."),
        ("🖼️ Photos", "Allows an app to access pictures and videos on your device.")
    ]

    for title, description in permissions:
        with st.expander(title):
            st.write(description)

    st.subheader("How to manage permissions")

    st.write("""
    You can usually review app permissions in your device's settings.

    **Good habits include:**

    1. Review which permissions each app has.
    2. Ask yourself whether the permission is necessary.
    3. Turn off permissions that an app does not need.
    4. Be careful about allowing apps to access your location all the time.
    5. Ask a trusted adult for help if you're unsure about a permission.

    Remember: You don't have to automatically approve every permission request.
    """)

    st.divider()

    # LESSON 4
    st.header("Lesson 4: Protecting Your Social Media Accounts")

    st.write("""
    Social media can be a great way to communicate and share things
    with friends. However, it is important to understand who can
    see your posts and personal information.
    """)

    st.subheader("Privacy settings to understand")

    privacy_settings = [
        ("Private accounts", "A private account limits who can see your posts and follow you."),
        ("Audience controls", "Many platforms let you choose who can see individual posts."),
        ("Tagging controls", "Some platforms let you review tags before they appear on your profile."),
        ("Blocking", "Blocking can prevent an account from contacting you or interacting with you."),
        ("Reporting", "Reporting allows you to alert a platform when an account or post violates its rules.")
    ]

    for title, description in privacy_settings:
        with st.expander(title):
            st.write(description)

    st.warning("""
    A private account does not guarantee complete privacy.
    Someone who can see your content may still take a screenshot
    or share it with others.
    """)

    st.divider()

    # LESSON 5
    st.header("Lesson 5: What If You Share Something Private?")

    st.write("""
    Everyone makes mistakes. If you accidentally share personal
    information online, try not to panic. There are steps you can
    take to protect yourself.
    """)

    st.subheader("What should you do?")

    steps = [
        ("1. Stop sharing", "Don't send any more personal information."),
        ("2. Remove the information if possible", "Delete the post or message if the platform allows it. Remember that others may already have saved or copied it."),
        ("3. Review your account", "Check your privacy settings and account security."),
        ("4. Change affected passwords", "If you shared a password, change it. Never reuse that password on other accounts."),
        ("5. Tell a trusted adult", "Ask a parent, guardian, teacher, or another trusted adult for help."),
        ("6. Report concerning activity", "If someone is misusing your information, report the account or activity through the platform.")
    ]

    for title, description in steps:
        with st.expander(title):
            st.write(description)

    st.divider()

    # KNOWLEDGE CHECK
    st.header("🧠 Knowledge Check")
    st.write("Test what you've learned about online privacy.")

    q1 = st.radio(
        "1. Which of the following is personal information?",
        [
            "Your favorite movie",
            "Your home address",
            "A fictional character's name",
            "The name of a video game"
        ],
        index=None,
        key="privacy_q1"
    )

    q2 = st.radio(
        "2. An app asks for access to your location, but its main purpose does not require it. What should you do?",
        [
            "Automatically allow it",
            "Give it permission forever",
            "Consider whether it needs access and review the permission",
            "Share your location with everyone"
        ],
        index=None,
        key="privacy_q2"
    )

    q3 = st.radio(
        "3. What is true about private social media accounts?",
        [
            "Nobody can ever save your posts",
            "They guarantee complete privacy",
            "Only the platform can see your posts",
            "They limit who can see your content, but others may still share it"
        ],
        index=None,
        key="privacy_q3"
    )

    if st.button("Submit Knowledge Check"):
        if q1 is None or q2 is None or q3 is None:
            st.warning("Please answer all three questions before submitting.")
        else:
            score = 0

            if q1 == "Your home address":
                score += 1

            if q2 == "Consider whether it needs access and review the permission":
                score += 1

            if q3 == "They limit who can see your content, but others may still share it":
                score += 1

            st.subheader(f"Your Score: {score}/3")

            if score == 3:
                st.success("Excellent work! You've got a strong understanding of online privacy.")
            elif score == 2:
                st.info("Good job! Review the lesson to strengthen your understanding.")
            else:
                st.warning("Keep learning! Review the sections above and try again.")

            st.write("""
            **Answer Review:**

            1. Your home address is personal information.
            2. You should review whether an app actually needs access to your location.
            3. Private accounts limit access, but they cannot prevent someone from saving or sharing content.
            """)

elif page == "Smart Online Decisions":
    st.title("🧠 Smart Online Decisions")
    st.write("Learn how to think critically, recognize risks, and make responsible choices online.")

    st.divider()

    # LESSON 1
    st.header("Lesson 1: Stop and Think Before You Click")

    st.write("""
    The internet gives us access to websites, games, videos, messages,
    and countless other resources. However, not everything online is
    trustworthy or safe.

    Sometimes a single click can lead to a suspicious website,
    an unwanted download, or an attempt to collect your personal
    information.

    Developing good online habits can help you avoid these situations.
    """)

    st.subheader("Five questions to ask before clicking")

    questions = [
        ("Do I recognize the website?", "Check that the website address matches the organization you intended to visit."),
        ("Was I expecting this message?", "Unexpected messages containing links or attachments deserve extra caution."),
        ("Is the offer realistic?", "Be skeptical of messages promising expensive prizes, free products, or rewards that seem too good to be true."),
        ("Is the website asking for private information?", "Think carefully before entering personal details, especially when a request is unexpected."),
        ("Am I being pressured?", "Messages that demand immediate action may be trying to prevent you from thinking carefully.")
    ]

    for title, description in questions:
        with st.expander(title):
            st.write(description)

    st.info("Good habit: When something online seems suspicious, pause and ask a trusted adult before taking action.")

    st.divider()

    # LESSON 2
    st.header("Lesson 2: Recognizing Trustworthy Information")

    st.write("""
    Not everything you read online is accurate. Websites, social media
    posts, videos, and articles can contain incorrect or misleading
    information.

    Learning how to evaluate information helps you make better
    decisions and avoid spreading false claims.
    """)

    st.subheader("How to evaluate a source")

    sources = [
        ("Who created it?", "Look for the author, organization, or group responsible for the information."),
        ("When was it published?", "Older information may no longer be accurate or relevant."),
        ("What evidence is provided?", "Reliable information should include facts, explanations, or evidence supporting its claims."),
        ("Do other sources agree?", "Compare important claims with other trustworthy sources."),
        ("Does the headline seem exaggerated?", "Headlines designed to create fear, anger, or excitement may not accurately represent the full story.")
    ]

    for title, description in sources:
        with st.expander(title):
            st.write(description)

    st.subheader("Be careful with misinformation")

    st.write("""
    **Misinformation** is false or inaccurate information that is
    shared, regardless of whether the person sharing it knows it is false.

    Before reposting an interesting or surprising claim:

    1. Read beyond the headline.
    2. Check where the information came from.
    3. Look for evidence.
    4. Compare it with reliable sources.
    5. Avoid sharing it if you cannot verify it.
    """)

    st.divider()

    # LESSON 3
    st.header("Lesson 3: Safe Online Interactions")

    st.write("""
    The internet allows people to communicate through games,
    social media, messaging apps, and online communities.

    While many online interactions are positive, you may encounter
    strangers, inappropriate messages, or people who do not have
    good intentions.
    """)

    st.subheader("Important online safety habits")

    interactions = [
        ("Be careful with strangers", "Someone online may not be who they claim to be. Avoid sharing private information with people you don't know."),
        ("Don't feel pressured", "You never have to respond to a message or request that makes you uncomfortable."),
        ("Keep conversations appropriate", "Avoid sending personal pictures or information to people you only know online."),
        ("Use blocking and reporting tools", "If someone behaves inappropriately, you can block or report their account."),
        ("Talk to a trusted adult", "If an online interaction worries you, tell a parent, guardian, teacher, or another trusted adult.")
    ]

    for title, description in interactions:
        with st.expander(title):
            st.write(description)

    st.warning("""
    Remember: Someone claiming to be your age, a friend, or a trusted
    person online does not automatically mean they are telling the truth.
    """)

    st.divider()

    # LESSON 4
    st.header("Lesson 4: Downloads, Games, and Online Offers")

    st.write("""
    Websites and apps sometimes offer free downloads, games,
    rewards, and other promotions. Some are legitimate, but others
    may be designed to trick users into downloading unsafe files
    or sharing personal information.
    """)

    st.subheader("Things to watch out for")

    downloads = [
        ("Unexpected downloads", "Be cautious if a website automatically starts downloading a file you did not request."),
        ("Fake prizes", "A message claiming you won a prize in a contest you never entered is suspicious."),
        ("Unknown websites", "Avoid downloading files from unfamiliar websites or untrusted sources."),
        ("Fake updates", "Be careful with pop-ups claiming your device needs an urgent update. Use your device's official update settings instead."),
        ("Unusual payment requests", "Ask a trusted adult before entering payment information or agreeing to an unfamiliar purchase.")
    ]

    for title, description in downloads:
        with st.expander(title):
            st.write(description)

    st.subheader("Before downloading something")

    st.write("""
    - Make sure you recognize and trust the source.
    - Check whether the download is actually necessary.
    - Avoid clicking advertisements that imitate download buttons.
    - Ask a trusted adult if you are unsure.
    - Keep your device and apps updated through official sources.
    """)

    st.divider()

    # LESSON 5
    st.header("Lesson 5: Cyberbullying and Being Respectful Online")

    st.write("""
    Cyberbullying is bullying that takes place through digital
    devices and online platforms. It can happen through messages,
    social media, online games, or other digital spaces.

    Everyone deserves to feel safe and respected online.
    """)

    st.subheader("Examples of cyberbullying")

    bullying = [
        ("Hurtful messages", "Sending repeated insulting or threatening messages."),
        ("Spreading rumors", "Sharing false or embarrassing information about someone."),
        ("Excluding others", "Intentionally using online groups or conversations to target someone."),
        ("Sharing private content", "Posting someone's private information, pictures, or messages without permission."),
        ("Impersonation", "Pretending to be someone else online to embarrass or harm them.")
    ]

    for title, description in bullying:
        with st.expander(title):
            st.write(description)

    st.subheader("What should you do if you experience or witness cyberbullying?")

    actions = [
        ("Don't participate", "Avoid joining in, encouraging the behavior, or spreading hurtful content."),
        ("Save relevant evidence", "If it is safe to do so, keep a record of concerning messages or posts."),
        ("Block and report", "Use the platform's tools to report the behavior and prevent further contact."),
        ("Tell a trusted adult", "A parent, guardian, teacher, or school counselor can help."),
        ("Support the person affected", "Show kindness and let them know they do not have to handle the situation alone.")
    ]

    for title, description in actions:
        with st.expander(title):
            st.write(description)

    st.divider()

    # LESSON 6
    st.header("Lesson 6: Your Responsibility Online")

    st.write("""
    Every person who uses the internet has a responsibility to
    treat others respectfully and make thoughtful decisions.

    Your online actions can affect other people, even when you
    are communicating through a screen.
    """)

    st.subheader("Ways to be a responsible digital citizen")

    responsibilities = [
        ("Think before posting", "Consider how your words and content might affect others."),
        ("Respect other people's privacy", "Don't share someone's personal information, photos, or messages without permission."),
        ("Give credit", "Recognize the original creator when using someone else's work."),
        ("Follow platform rules", "Use websites, apps, and games according to their rules."),
        ("Be kind", "Communicate respectfully, even when you disagree with someone.")
    ]

    for title, description in responsibilities:
        with st.expander(title):
            st.write(description)

    st.info("Being a good digital citizen means making choices that help create a safer, more respectful online community.")

    st.divider()

    # KNOWLEDGE CHECK
    st.header("🧠 Knowledge Check")
    st.write("Test what you've learned about making smart online decisions.")

    q1 = st.radio(
        "1. You receive a message saying you won an expensive prize in a contest you never entered. What should you do?",
        [
            "Click the link immediately",
            "Enter your personal information to claim it",
            "Treat it as suspicious and avoid clicking the link",
            "Forward it to all your friends"
        ],
        index=None,
        key="decisions_q1"
    )

    q2 = st.radio(
        "2. You see a surprising claim on social media. What is the best way to check whether it is accurate?",
        [
            "Believe it if it has many likes",
            "Share it before checking",
            "Only read the headline",
            "Compare it with reliable sources and look for evidence"
        ],
        index=None,
        key="decisions_q2"
    )

    q3 = st.radio(
        "3. Someone is being bullied in an online game. What is a responsible response?",
        [
            "Join in so you don't become a target",
            "Encourage the behavior",
            "Avoid participating, report the behavior, and tell a trusted adult",
            "Share the messages with more players"
        ],
        index=None,
        key="decisions_q3"
    )

    q4 = st.radio(
        "4. A website displays a pop-up saying your device needs an urgent update. What should you do?",
        [
            "Click the pop-up immediately",
            "Close the pop-up and check for updates through your device's official settings",
            "Download whatever file it offers",
            "Enter your password into the pop-up"
        ],
        index=None,
        key="decisions_q4"
    )

    if st.button("Submit Knowledge Check"):
        if q1 is None or q2 is None or q3 is None or q4 is None:
            st.warning("Please answer all four questions before submitting.")
        else:
            score = 0

            if q1 == "Treat it as suspicious and avoid clicking the link":
                score += 1

            if q2 == "Compare it with reliable sources and look for evidence":
                score += 1

            if q3 == "Avoid participating, report the behavior, and tell a trusted adult":
                score += 1

            if q4 == "Close the pop-up and check for updates through your device's official settings":
                score += 1

            st.subheader(f"Your Score: {score}/4")

            if score == 4:
                st.success("Excellent work! You understand how to make smart online decisions.")
            elif score >= 2:
                st.info("Good effort! Review the lessons to strengthen your knowledge.")
            else:
                st.warning("Keep learning! Review the lessons above and try again.")

            st.write("""
            **Answer Review:**

            1. Treat unexpected prize messages as suspicious.
            2. Compare claims with reliable sources and look for evidence.
            3. Don't participate in bullying. Report it and seek help.
            4. Use your device's official settings to check for updates.
            """)


elif page == "Digital Footprint":
    st.title("👣 Your Digital Footprint")
    st.write("Learn how your online activity creates a digital footprint and how to manage your online reputation.")

    st.divider()

    # LESSON 1
    st.header("Lesson 1: What Is a Digital Footprint?")

    st.write("""
    A **digital footprint** is the trail of information you leave behind
    when you use the internet.

    Every time you post a picture, leave a comment, visit a website,
    or interact with an online service, you may contribute to your
    digital footprint.

    Some information is easy to see, while other information may be
    collected in the background.
    """)

    st.subheader("Everyday examples of a digital footprint")

    examples = [
        ("Social media posts", "Pictures, videos, comments, and updates you share."),
        ("Online searches", "Searches you make using search engines."),
        ("Website activity", "Websites you visit and information collected through cookies or other technologies."),
        ("Online purchases", "Records of purchases and transactions made through online services."),
        ("Gaming activity", "Usernames, messages, profiles, and activity in online games."),
        ("Reviews and comments", "Opinions and feedback you leave on websites and apps.")
    ]

    for title, description in examples:
        with st.expander(title):
            st.write(description)

    st.info("Important: Your digital footprint can include information you intentionally share and information collected while you use online services.")

    st.divider()

    # LESSON 2
    st.header("Lesson 2: Active vs. Passive Digital Footprints")

    st.write("""
    Digital footprints are commonly divided into two categories:
    active and passive.

    Understanding the difference helps you recognize how information
    about you can become part of your online presence.
    """)

    st.subheader("Active digital footprints")

    st.write("""
    An **active digital footprint** is information you intentionally
    share or create online.

    Examples include:
    """)

    active = [
        "Posting a picture on social media.",
        "Writing a comment on a video.",
        "Creating an online profile.",
        "Sending a public message in an online community.",
        "Submitting a review or rating."
    ]

    for item in active:
        st.markdown(f"- {item}")

    st.subheader("Passive digital footprints")

    st.write("""
    A **passive digital footprint** is information collected about
    your online activity, sometimes without you actively posting
    or submitting it.
    
    Examples include:
    """)

    passive = [
        "A website recording which pages you visit.",
        "A service collecting information about your device.",
        "Cookies remembering certain website preferences.",
        "An app collecting usage information.",
        "A website using analytics to understand how visitors use it."
    ]

    for item in passive:
        st.markdown(f"- {item}")

    st.warning("""
    You may not always see when information is being collected.
    Reviewing privacy settings and understanding app permissions
    can help you make more informed choices.
    """)

    st.divider()

    # LESSON 3
    st.header("Lesson 3: Your Digital Footprint Can Last")

    st.write("""
    Something you post online may remain available longer than you
    expect.

    Even if you delete a post, someone may have already taken a
    screenshot, saved a copy, or shared it somewhere else.

    This is why it is important to think carefully before posting.
    """)

    st.subheader("Why can online information be difficult to remove?")

    lasting = [
        ("Screenshots", "Other people can capture an image of a post or message."),
        ("Shared content", "Someone may copy or repost your content on another platform."),
        ("Saved information", "Websites and services may keep certain records according to their policies."),
        ("Search results", "Some information may continue appearing in search results after the original post is removed."),
        ("Backups and archives", "Copies of information may exist even after something is deleted from its original location.")
    ]

    for title, description in lasting:
        with st.expander(title):
            st.write(description)

    st.subheader("Think before you post")

    st.write("""
    Before sharing something online, ask yourself:

    1. Would I be comfortable with a teacher or family member seeing this?
    2. Could this post embarrass or hurt someone?
    3. Does it reveal private information?
    4. Would I be comfortable with this being seen in the future?
    5. Am I sharing something that belongs to someone else?

    Taking a moment to think can help prevent problems later.
    """)

    st.divider()

    # LESSON 4
    st.header("Lesson 4: Your Digital Footprint and Your Future")

    st.write("""
    Your online presence can influence how other people understand
    your interests, personality, and behavior.

    As you get older, your digital footprint may be seen by people
    such as teachers, coaches, colleges, or future employers.

    This does not mean you should be afraid of using the internet.
    It means you should understand that online actions can have
    real-world effects.
    """)

    st.subheader("How your digital footprint might affect you")

    future = [
        ("School opportunities", "Online behavior may influence how others view your responsibility and judgment."),
        ("College applications", "Some organizations may review publicly available online information."),
        ("Future employment", "Some employers review public online profiles when learning about applicants."),
        ("Relationships", "Posts and comments can affect friendships and how people view one another."),
        ("Personal reputation", "Your online activity can contribute to the impression others form about you.")
    ]

    for title, description in future:
        with st.expander(title):
            st.write(description)

    st.info("Your digital footprint does not define your entire future. People learn, grow, and change. Making thoughtful choices now can help build a positive online presence.")

    st.divider()

    # LESSON 5
    st.header("Lesson 5: Building a Positive Digital Footprint")

    st.write("""
    A digital footprint is not automatically bad. The internet can
    also be used to show creativity, kindness, interests, and
    achievements.

    You can take steps to build a positive online presence.
    """)

    st.subheader("Five ways to build a positive digital footprint")

    positive = [
        ("Share positive content", "Post things that reflect your interests, creativity, and accomplishments."),
        ("Treat others respectfully", "Communicate kindly and avoid hurtful comments."),
        ("Protect personal information", "Avoid sharing private details about yourself or other people."),
        ("Think before posting", "Consider whether something could cause problems later."),
        ("Review your online presence", "Check your profiles and remove content that you no longer want publicly available, when possible.")
    ]

    for title, description in positive:
        with st.expander(title):
            st.write(description)

    st.divider()

    # LESSON 6
    st.header("Lesson 6: Managing Your Digital Footprint")

    st.write("""
    You may not be able to control everything that appears online
    about you, but you can take steps to manage your own accounts
    and information.
    """)

    st.subheader("Steps you can take")

    management = [
        ("Review your profiles", "Look through your social media profiles and check what information is publicly visible."),
        ("Check privacy settings", "Review who can see your posts, profile details, and activity."),
        ("Remove unwanted content", "Delete posts or comments you no longer want on your own accounts, when possible."),
        ("Review app permissions", "Understand what information your apps collect and which permissions they use."),
        ("Think about old accounts", "Review accounts you no longer use and consider closing them through their official settings."),
        ("Ask for help", "If someone shares private information about you, tell a trusted adult and use the platform's reporting tools.")
    ]

    for title, description in management:
        with st.expander(title):
            st.write(description)

    st.warning("""
    Remember: Deleting a post does not guarantee that every copy
    disappears. Prevention and careful sharing are important.
    """)

    st.divider()

    # KNOWLEDGE CHECK
    st.header("🧠 Knowledge Check")
    st.write("Test what you've learned about digital footprints.")

    q1 = st.radio(
        "1. What is a digital footprint?",
        [
            "A record of information connected to your online activity",
            "A picture of your actual footprint",
            "Only the photos you post online",
            "A list of your favorite websites"
        ],
        index=None,
        key="footprint_q1"
    )

    q2 = st.radio(
        "2. Which is an example of an active digital footprint?",
        [
            "A website collecting usage statistics",
            "A service remembering your device information",
            "Posting a comment on a video",
            "A website recording which pages you visit"
        ],
        index=None,
        key="footprint_q2"
    )

    q3 = st.radio(
        "3. Why might deleting a post not completely remove it?",
        [
            "Deleted posts automatically become public",
            "Someone may have saved or shared a copy",
            "Deleting posts is never allowed",
            "Every deleted post is sent to your school"
        ],
        index=None,
        key="footprint_q3"
    )

    q4 = st.radio(
        "4. Which is a good way to build a positive digital footprint?",
        [
            "Posting private information",
            "Making hurtful comments",
            "Sharing content without permission",
            "Communicating respectfully and sharing positive content"
        ],
        index=None,
        key="footprint_q4"
    )

    q5 = st.radio(
        "5. What is one way to manage your digital footprint?",
        [
            "Ignore all privacy settings",
            "Share every personal detail",
            "Review your profiles and privacy settings",
            "Assume everything disappears when deleted"
        ],
        index=None,
        key="footprint_q5"
    )

    if st.button("Submit Knowledge Check"):
        if q1 is None or q2 is None or q3 is None or q4 is None or q5 is None:
            st.warning("Please answer all five questions before submitting.")
        else:
            score = 0

            if q1 == "A record of information connected to your online activity":
                score += 1

            if q2 == "Posting a comment on a video":
                score += 1

            if q3 == "Someone may have saved or shared a copy":
                score += 1

            if q4 == "Communicating respectfully and sharing positive content":
                score += 1

            if q5 == "Review your profiles and privacy settings":
                score += 1

            st.subheader(f"Your Score: {score}/5")

            if score == 5:
                st.success("Excellent work! You understand how to manage your digital footprint.")
            elif score >= 3:
                st.info("Good job! Review the lessons to strengthen your understanding.")
            else:
                st.warning("Keep learning! Review the lessons above and try again.")

            st.write("""
            **Answer Review:**

            1. A digital footprint is a record of information connected to online activity.
            2. Posting a comment is an active digital footprint.
            3. Someone may have saved or shared a copy of a deleted post.
            4. Respectful communication and positive content help build a good digital footprint.
            5. Reviewing profiles and privacy settings helps manage your online presence.
            """)


elif page == "Final Quiz":
    st.title("🏆 Internet Safety Final Quiz")
    st.write("Put your internet safety knowledge to the test!")
    
    st.divider()

    st.header("Before You Begin")

    st.write("""
    This quiz covers the six topics you've explored throughout
    Internet Safety Academy.

    - Spot the Scam
    - Password Protection
    - Online Privacy
    - Smart Online Decisions
    - Digital Footprint
    - Responsible Online Behavior

    There are 10 questions. Choose the best answer for each one,
    then submit your quiz to see your results.
    """)

    st.info("Take your time! Read each question carefully.")

    st.divider()

    # QUIZ QUESTIONS
    questions = [
        {
            "topic": "Spot the Scam",
            "question": "1. You receive an unexpected email claiming your account will be closed unless you click a link immediately. What should you do?",
            "options": [
                "Click the link before your account closes",
                "Reply with your password",
                "Treat the message as suspicious and verify it through the official website",
                "Forward the email to everyone you know"
            ],
            "answer": "Treat the message as suspicious and verify it through the official website",
            "explanation": "Scam messages often use urgent language to pressure people into clicking suspicious links or sharing private information. Always verify unexpected messages through an official source."
        },
        {
            "topic": "Spot the Scam",
            "question": "2. Which of these is a common warning sign of a scam?",
            "options": [
                "A message you were expecting from a known contact",
                "A request for personal information combined with urgent threats",
                "A website you regularly use",
                "A message with correct spelling"
            ],
            "answer": "A request for personal information combined with urgent threats",
            "explanation": "Scammers may pressure people with threats or urgent requests to get them to act without thinking."
        },
        {
            "topic": "Password Protection",
            "question": "3. What is one of the best ways to protect your online accounts?",
            "options": [
                "Use the same password everywhere",
                "Use your birthday as your password",
                "Share your password with friends",
                "Use a unique, strong password for each account"
            ],
            "answer": "Use a unique, strong password for each account",
            "explanation": "Unique passwords help prevent one compromised account from putting your other accounts at risk."
        },
        {
            "topic": "Password Protection",
            "question": "4. What does two-factor authentication do?",
            "options": [
                "Adds another step to verify your identity when signing in",
                "Makes your password shorter",
                "Shares your password with another device",
                "Automatically deletes your account"
            ],
            "answer": "Adds another step to verify your identity when signing in",
            "explanation": "Two-factor authentication adds another layer of protection by requiring an additional verification step."
        },
        {
            "topic": "Online Privacy",
            "question": "5. Which of these should generally be kept private online?",
            "options": [
                "Your favorite movie",
                "Your favorite color",
                "Your home address",
                "Your favorite fictional character"
            ],
            "answer": "Your home address",
            "explanation": "Your home address is personal information that can reveal where you live."
        },
        {
            "topic": "Online Privacy",
            "question": "6. An app requests access to your location, but its features do not seem to require it. What should you do?",
            "options": [
                "Automatically allow access",
                "Review whether the app actually needs the permission",
                "Share your location publicly",
                "Give every app access to everything"
            ],
            "answer": "Review whether the app actually needs the permission",
            "explanation": "Apps should only have access to information and device features they reasonably need. Review permissions before approving them."
        },
        {
            "topic": "Smart Online Decisions",
            "question": "7. You see a surprising claim on social media. What should you do before sharing it?",
            "options": [
                "Share it immediately",
                "Believe it if it has many likes",
                "Only read the headline",
                "Check reliable sources and look for evidence"
            ],
            "answer": "Check reliable sources and look for evidence",
            "explanation": "Not everything online is accurate. Checking multiple reliable sources helps prevent the spread of misinformation."
        },
        {
            "topic": "Smart Online Decisions",
            "question": "8. Someone is being bullied in an online game. What is the most responsible response?",
            "options": [
                "Join in",
                "Share the messages with more players",
                "Avoid participating, report the behavior, and tell a trusted adult",
                "Encourage the person bullying them"
            ],
            "answer": "Avoid participating, report the behavior, and tell a trusted adult",
            "explanation": "Responsible digital citizens do not participate in bullying. Reporting the behavior and getting help can make online spaces safer."
        },
        {
            "topic": "Digital Footprint",
            "question": "9. What is an example of an active digital footprint?",
            "options": [
                "A website collecting usage statistics",
                "Posting a comment on a video",
                "A service recording device information",
                "A website remembering your preferences"
            ],
            "answer": "Posting a comment on a video",
            "explanation": "An active digital footprint includes information you intentionally create or share, such as posts, comments, and online profiles."
        },
        {
            "topic": "Digital Footprint",
            "question": "10. Why should you think carefully before posting something online?",
            "options": [
                "Everything online disappears immediately",
                "Only your friends can ever see your posts",
                "Deleting something guarantees every copy disappears",
                "Someone may save or share your content, even after you delete it"
            ],
            "answer": "Someone may save or share your content, even after you delete it",
            "explanation": "Screenshots, saved copies, and reposts can cause online content to remain available even after the original is deleted."
        }
    ]

    # DISPLAY QUESTIONS
    st.header("Quiz Questions")

    answers = []

    for i, question in enumerate(questions):
        st.subheader(f"Question {i + 1}: {question['topic']}")

        answer = st.radio(
            question["question"],
            question["options"],
            index=None,
            key=f"final_quiz_q{i}"
        )

        answers.append(answer)
        st.divider()

    # SUBMIT QUIZ
    if st.button("Submit Final Quiz", key="submit_final_quiz"):
        if None in answers:
            st.warning("Please answer all 10 questions before submitting.")
        else:
            score = 0

            for i, question in enumerate(questions):
                if answers[i] == question["answer"]:
                    score += 1

            percentage = int((score / len(questions)) * 100)

            st.header("Your Results")

            st.metric("Final Score", f"{score}/10", f"{percentage}%")

            if score == 10:
                st.success("Perfect score! Outstanding work! You're an Internet Safety Academy expert!")
            elif score >= 8:
                st.success("Excellent job! You have a strong understanding of internet safety.")
            elif score >= 6:
                st.info("Good effort! Review the questions you missed to strengthen your knowledge.")
            elif score >= 4:
                st.warning("You're making progress! Revisit the lessons and try again.")
            else:
                st.warning("Keep learning! Review the lessons and give the quiz another try.")

            st.divider()

            st.header("Answer Review")

            for i, question in enumerate(questions):
                if answers[i] == question["answer"]:
                    st.success(f"Question {i + 1}: Correct!")
                else:
                    st.error(f"Question {i + 1}: Incorrect")

                st.write(f"**Correct answer:** {question['answer']}")
                st.write(question["explanation"])
                st.divider()

            st.subheader("Congratulations on Completing the Quiz!")

            st.write("""
            You've completed the Internet Safety Academy Final Quiz!

            Remember that internet safety is something you practice
            every day. Keep thinking before you click, protect your
            personal information, and treat others respectfully online.

            **Stay safe and make smart decisions online!**
            """)


elif page == "Student Feedback":

   
    from datetime import datetime

    st.title("📝 Student Feedback")

    st.write("""
    Thank you for exploring the Internet Safety Academy!

    Your feedback will help us improve this website and make
    internet safety education more helpful for other students.

    This form is anonymous. Please do not include your name,
    email address, school, or other personal information.
    """)

    st.divider()

    st.subheader("1. How would you rate the website?")

    rating = st.radio(
        "Choose one:",
        [
            "⭐ Excellent",
            "🙂 Good",
            "😐 Okay",
            "🙁 Needs improvement"
        ],
        index=None
    )

    st.divider()

    st.subheader("2. What was the most useful thing you learned?")

    useful_lesson = st.selectbox(
        "Choose a lesson:",
        [
            "Select a lesson",
            "Spot the Scam",
            "Password Protection",
            "Online Privacy",
            "Smart Online Decisions",
            "Digital Footprint",
            "Final Quiz"
        ]
    )

    st.divider()

    st.subheader("3. What could we improve?")

    improvements = st.text_area(
        "Was anything confusing, difficult, or missing? "
        "What would make the website better?",
        placeholder="Share your suggestions here..."
    )

    st.divider()

    st.subheader("4. Any other comments?")

    comments = st.text_area(
        "Is there anything else you'd like us to know?",
        placeholder="Write your comments here..."
    )

    st.caption(
        "Please remember: Do not include personal information "
        "in your responses."
    )

    if st.button("Submit Feedback"):

        if rating is None:
            st.warning("Please select a website rating before submitting.")

        else:
         
            try:
                import gspread

                client = gspread.service_account_from_dict(
                    dict(st.secrets["gcp_service_account"])
                )

                worksheet = client.open(
                    "Utah Legacy Project - Student Feedback"
                ).sheet1

                worksheet.append_row([
                    datetime.now().strftime("%Y-%m-%d %H:%M"),
                    rating,
                    useful_lesson,
                    improvements,
                    comments
                ])

                st.success(
                    "Thank you! Your anonymous feedback has been submitted."
                )

            except Exception:
                st.error(
                    "We couldn't submit your feedback right now. "
                    "Please try again later."
                )

    st.divider()

    st.caption(
        "Your feedback helps make the Internet Safety Academy better "
        "for future students."
    )
else:
  
    st.title(page)
    st.info("This section is currently under construction. We'll build it together!")

