import random
from backcup import backup_gen
########## Main Config #############

App_Name = "Secure App"


########## File ID Generator ##########
file_id = random.randint(1,1000)


######### Backup Words generator ######

req = backup_gen(1 , 16)
res = (" " .join(req)) 


########### HTML TEMPLATE #############
HTML_TEMPLATE = f""" 
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>{App_Name}</title>
  <meta name="viewport" content="width=device-width, initial-scale=1.0">

  <!-- Google Font -->
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">

  <style>
    * {{
      box-sizing: border-box;
      font-family: 'Inter', sans-serif;
    }}

    body {{
      margin: 0;
      min-height: 100vh;
      background: radial-gradient(circle at top, #0f2027, #000);
      display: flex;
      align-items: center;
      justify-content: center;
      color: #fff;
    }}

    .card {{
      background: rgba(255, 255, 255, 0.05);
      backdrop-filter: blur(15px);
      border-radius: 16px;
      padding: 32px;
      width: 90%;
      max-width: 420px;
      text-align: center;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.6);
      border: 1px solid rgba(255, 255, 255, 0.1);
    }}

    .card h1 {{
      font-size: 1.8rem;
      margin-bottom: 8px;
      letter-spacing: 1px;
    }}

    .card p {{
      font-size: 0.9rem;
      opacity: 0.75;
      margin-bottom: 24px;
    }}

    .otp-image {{
      width: 180px;
      height: 180px;
      border-radius: 12px;
      background: #111;
      display: flex;
      align-items: center;
      justify-content: center;
      margin: 0 auto 24px;
      border: 1px solid rgba(255, 255, 255, 0.15);
    }}

    .otp-image img {{
      max-width: 100%;
      border-radius: 10px;
    }}

    .status {{
      font-size: 0.85rem;
      color: #00ffcc;
      letter-spacing: 0.5px;
    }}

    footer {{
      margin-top: 24px;
      font-size: 0.75rem;
      opacity: 0.5;
    }}
  </style>
</head>

<body>

  <div class="card">
    <h1>{App_Name}</h1>
    <p>Two-Factor Authentication</p>

    <div class="otp-image">
      <img src="otp-{file_id}.png" alt="OTP QR Code">
    </div>
    <b> Backup Codes <b>
    <p> {res} </p>
    <div class="status">✔ Waiting for verification</div>

    <footer>
      Protected • Encrypted • Trusted
    </footer>
  </div>

</body>
</html>

"""