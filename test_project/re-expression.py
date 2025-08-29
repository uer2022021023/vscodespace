import re

def is_vaild_email(email):
    pattern = r'[0-9a-zA-Z]{1,19}@[0-9a-zA-Z]{1,13}\.(com|cn|net|org)$'
    if re.match(pattern,email) is None:
        return False
    return True

def name_of_email(email):
    pattern = r'([0-9a-zA-Z]{1,19})@[0-9a-zA-Z]{1,13}\.(com|cn|net|org)$'
    match = re.match(pattern,email)
    if match:
        return match.group(1)
    return None

if __name__ == "__main__":

 print(is_vaild_email('jasdlfh@sjafdl.com'))
 print(name_of_email('jasdlfh@sjafdl.com'))
 
