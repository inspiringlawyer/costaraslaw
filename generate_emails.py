import os

template_wrapper = """<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{subject}</title>
    <style>
        body {{ margin: 0; padding: 0; font-family: Arial, sans-serif; background-color: #f4f4f4; color: #333333; }}
        .wrapper {{ width: 100%; table-layout: fixed; background-color: #f4f4f4; padding-bottom: 40px; padding-top: 40px; }}
        .main {{ background-color: #ffffff; margin: 0 auto; width: 100%; max-width: 600px; border-spacing: 0; color: #333333; border-radius: 8px; overflow: hidden; box-shadow: 0 4px 10px rgba(0,0,0,0.05); text-align: left; }}
        .header {{ padding: 30px 40px; text-align: center; border-bottom: 1px solid #eeeeee; }}
        .header img {{ max-width: 200px; height: auto; }}
        .content {{ padding: 40px; font-size: 16px; line-height: 1.6; }}
        h1, h2 {{ color: #0B1D3A; margin-top: 0; }}
        p {{ margin-bottom: 20px; }}
        .button-wrapper {{ text-align: center; margin: 30px 0; }}
        .button {{ background-color: #C5A059; color: #ffffff !important; text-decoration: none; padding: 14px 24px; border-radius: 4px; display: inline-block; font-weight: bold; }}
        .footer {{ background-color: #0B1D3A; color: #ffffff; padding: 30px 40px; font-size: 14px; line-height: 1.5; text-align: center; }}
        .footer a {{ color: #C5A059; text-decoration: none; }}
        .ps-section {{ border-top: 1px solid #eeeeee; padding-top: 20px; margin-top: 30px; font-size: 14px; font-style: italic; color: #555555; }}
        .ps-section a {{ color: #0B1D3A; font-weight: bold; text-decoration: underline; }}
    </style>
</head>
<body>
    <center class="wrapper">
        <table class="main" width="100%">
            <!-- Header -->
            <tr>
                <td class="header">
                    <img src="https://assets.cdn.filesafe.space/7ddkjb0m1qKwq9PPcv33/media/68c4ce722ed9a51872aa9465.png" alt="Costaras Law" />
                </td>
            </tr>
            <!-- Body -->
            <tr>
                <td class="content">
                    {body}
                    
                    <div class="ps-section">
                        P.S. If you have any questions, <a href="https://link.marketingfirepower.app/widget/booking/j70xAJroOWmehbYXVQkI">schedule a quick call with Nicholas or our senior paralegal here</a>.
                    </div>
                </td>
            </tr>
            <!-- Footer -->
            <tr>
                <td class="footer">
                    <strong>Costaras Law</strong><br>
                    <span style="color: #cccccc;">Modern Business & Estate Planning</span><br><br>
                    <a href="https://costaraslaw.com">Visit our website</a>
                </td>
            </tr>
        </table>
    </center>
</body>
</html>
"""

emails = [
    {
        "filename": "1_Proposal_and_Next_Steps.html",
        "subject": "Proposal + next steps",
        "body": """<p>Hi [NAME],</p>
<p>It was a pleasure connecting with you on the phone today. I'm grateful you found us on Google!</p>
<p>Thank you for sharing the details of your family and assets. Based on our conversation, it seems like your primary goal is to set up your family's trust to ensure your son is taken care of when you're gone and that you have the proper structure for the wealth you are building.</p>
<p>To ensure your son is protected and your assets avoid probate, the game plan is as follows:</p>
<ul style="margin-bottom: 20px; padding-left: 20px;">
    <li>Prepare your Revocable Living Trust document</li>
    <li>Prepare a Pour Over Will for you</li>
    <li>Prepare your Powers of Attorney (for legal and healthcare)</li>
    <li>Prepare your Living Will</li>
    <li>Fund your trusts (transferring assets into your new Trust), including your:
        <ul style="margin-bottom: 0; padding-left: 20px;">
            <li>Home</li>
            <li>Business</li>
            <li>Financial accounts</li>
            <li>Life Insurance</li>
        </ul>
    </li>
</ul>
<p>To prepare your estate planning documents (your revocable living trust, pour over will, powers of attorney, and living will), the legal document preparation is $[Amount].</p>
<p>To transfer the assets into the trust, it's $[Amount] per transfer. For your home and your business, the legal fees are $[Amount], plus a $39.50 county filing fee.</p>
<p>The total legal investment for your estate planning documents, funding the trust, and forming your new LLCs is $[Amount] plus the filing fee of $39.50.</p>
<p>For your financial accounts and life insurance, transferring them into your trust is a relatively easy process with them directly. We will discuss how to make that happen as we move through the process.</p>
<p>Your legal services include the full preparation of everything you need, my support through the process every step of the way, and a 100% full satisfaction guarantee. No matter how long it takes, how many conversations need to happen, or revisions required, your estate plan is not complete until you are fully satisfied.</p>
<p>With everything sounding good to you, the next steps from here would be to sign an engagement agreement and process the invoice for the retainer. Once those are taken care of, you'll receive a questionnaire where you fill out all the details needed to get your estate plan prepared.</p>
<p>Any questions about any of the above, please let me know.</p>
<p>Otherwise, looking forward to getting things started for you!</p>
<p>Thank you again,<br>Nicholas</p>"""
    },
    {
        "filename": "2_Soft_Check_In.html",
        "subject": "Quick question",
        "body": """<p>Hi [NAME],</p>
<p>Thinking about our conversation and what you shared about wanting to make sure your son is fully taken care of, that really stuck with me.</p>
<p>Most families I speak with are in the same spot you're in. They know they want this handled, but it's just a matter of making it simple and getting started the right way.</p>
<p>From everything you shared, you're very close to having a complete plan that protects him, avoids probate, and gives you peace of mind knowing everything is set up properly.</p>
<p>Would it be helpful to jump on a quick 10–15 minute call to walk through any final questions and make sure everything feels comfortable before moving forward?</p>
<p>Happy to make this easy for you.</p>
<p>At your service,<br>Nicholas</p>"""
    },
    {
        "filename": "3_Personal_Connection_Follow_Up.html",
        "subject": "Your [subject] protection is one step away",
        "body": """<p>[NAME],</p>
<p>What you shared about wanting your [family] fully taken care of — that stays with me.</p>
<p>Right now, nothing is in place. If something unexpected happened today, your assets would go through probate, and the decisions about your care and his future would be left to whoever the court appoints.</p>
<p>That's not the outcome you want for him.</p>
<p>The plan is already designed. Your trust, your pour-over will, your powers of attorney — everything is ready to be built the moment you move forward.</p>
<p>One step changes all of it:</p>

<div class="button-wrapper">
    <a href="#" class="button">Sign the Agreement + Get Your Questionnaire &rarr;</a>
</div>

<p>If there's a final question holding things up, reply here or book a quick 10-minute call. There's no reason this has to stay unfinished.</p>

<p>At your service,<br>Nicholas</p>"""
    },
    {
        "filename": "4_The_Cost_of_Waiting.html",
        "subject": "The one thing families regret most",
        "body": """<p>[NAME],</p>
<p>The families who struggle most aren't the ones who made the wrong plan.</p>
<p>They're the ones who never finished one.</p>
<p>Right now, your son has no legal protection if something happens to you unexpectedly. Your assets would go through probate. Decisions about your care would be left to chance.</p>
<p>That changes the moment your questionnaire is submitted and your documents are in motion.</p>
<p>Everything is already mapped out. The plan is ready. The only thing missing is your signature to get it started.</p>

<div class="button-wrapper">
    <a href="#" class="button">Sign the Engagement Agreement + Submit Your Retainer &rarr;</a>
</div>

<p>Once that's done, your questionnaire goes out immediately and your estate plan gets underway.</p>
<p>At your service,<br>Nicholas</p>"""
    },
    {
        "filename": "5_Remove_the_Friction.html",
        "subject": "Here's exactly what happens next",
        "body": """<p>[NAME],</p>
<p>Sometimes it helps to see the full picture before taking the next step.</p>
<p>Here's exactly how this works once you move forward:</p>

<ul style="margin-bottom: 20px; padding-left: 20px;">
    <li><strong>1. Sign the engagement agreement</strong> — takes about 5 minutes</li>
    <li><strong>2. Submit your retainer</strong> — processed securely online</li>
    <li><strong>3. Receive your questionnaire</strong> — fill it out at your own pace with all your family and asset details</li>
    <li><strong>4. Review and approve your documents</strong> — every revision included until you're fully satisfied</li>
    <li><strong>5. Sign and fund your trust</strong> — your son is protected, your assets avoid probate</li>
</ul>

<p>That's it.</p>
<p>No surprises. No pressure. A clear path from where you are now to a plan that's fully in place.</p>
<p>Ready to get started?</p>

<div class="button-wrapper">
    <a href="#" class="button">Sign the Agreement + Get Your Questionnaire &rarr;</a>
</div>

<p>At your service,<br>Nicholas</p>"""
    },
    {
        "filename": "6_Social_Proof_and_Stakes.html",
        "subject": "What other Ohio families are getting right",
        "body": """<p>Hi [NAME],</p>
<p>Most Ohio families assume they have more time to get this done.</p>
<p>Then life moves fast—an illness, an accident, a sudden change—and the plan that was "almost ready" never gets finished.</p>
<p>The families who avoid that outcome aren't different from you. They just made the decision to get it done before they had to.</p>
<p>Your plan is already designed. Your son's protection is one step away.</p>

<div class="button-wrapper">
    <a href="#" class="button">Complete Your Engagement Agreement &rarr;</a>
</div>

<p>If anything is still unclear or you'd like to talk through a final question, a 10-minute call is all it takes.</p>
<p>At your service,<br>Nicholas</p>"""
    },
    {
        "filename": "7_Last_Touchpoint.html",
        "subject": "Leaving this with you",
        "body": """<p>[NAME],</p>
<p>This will be the last follow-up for now.</p>
<p>Your family's plan is ready to be built. Everything discussed on the call—your trust, your son's protection, your powers of attorney—is within reach.</p>
<p>If the timing isn't right, that's completely understood. But when it is, the next step is simple:</p>

<div class="button-wrapper">
    <a href="#" class="button">Sign the Engagement Agreement + Submit Your Questionnaire &rarr;</a>
</div>

<p>The door is always open.</p>
<p>At your service,<br>Nicholas</p>"""
    }
]

import os
os.makedirs('email_sequence', exist_ok=True)

for email in emails:
    filepath = os.path.join('email_sequence', email['filename'])
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(template_wrapper.format(subject=email['subject'], body=email['body']))

print("Successfully generated all email templates.")
