import pyotp
import qrcode
from logs import txt_failed_logs , txt_success_logs
from config import file_id , HTML_TEMPLATE, App_Name
from backcup import backup_gen



def clear():
    print("\033[2J")

clear()



    

#key = pyotp.random_base32() if you want randomize the key for real application
###################### OTP MAKING ################################
key = "KRUGKIDROVUWG2ZAMJZG653OEBTG66BANJ2W24DTEBXXMZLSEB2GQZJANRQXU6JAMRXWOLQ="
totp = pyotp.TOTP(key)
uri = totp.provisioning_uri(name="user@gmail.com" , issuer_name=f"{App_Name}")


############### QR CODE MAKE & SAVE ###############
img = qrcode.make(uri)
type(img)
img.save(f"tmp/otp-{file_id}.png")
print("QR GENERATE & SAVED SUCEESFULY")

############## REPORT MAKE ######################
with open (f"tmp/{file_id}.html" , "a" , encoding="utf-8") as report:
  report.write(HTML_TEMPLATE)
  print("Report Maked Succesfuy")



################## OTP Validator ################

inputtab = (input("Please Enter you OTP :"))
if totp.verify(inputtab):
    print("True")    
    txt_success_logs(inputtab)
else :
    print("False")       
    txt_failed_logs(inputtab)





