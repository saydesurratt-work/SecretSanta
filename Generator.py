import EmailCredentials
import random
import smtplib 

class SecretSanta:
    def __init__(self):
        self.info = {}
        self.selection = {}
        self.participants = 0 
        self.budget = 0 

    def collect_participants(self):
        """Prompt for participant count, budget, and participant contact info."""
        self.participants = int(input('What is the total number of participants?:'))
        self.budget = int(input('What is the set budget for Secret Santa Gifts?: $'))

        while len(self.info) < self.participants:
            name = input('What is the name of the participant?: ')
            if name in self.info:
                print('That name is already taken, please choose a different one.')
                continue 
            email = input('What is their email?: ')
            address = input('What is their address?: ')
            self.info[name]= [email, address]

    def assign_pairs(self):
         """Create a Secret Santa assignment with no one drawing themselves."""
        choices = [name for name in self.info]
        for person in self.info: 
            secretperson = random.choice(choices) 
            while secretperson == person: 
                secretperson = random.choice(choices)
                if secretperson == person: 
                    continue 
                break
            self.selection[person] = secretperson
            ind = choices.index(secretperson)
            choices.pop(ind)

    def send_emails(self):
        """Send emails to each participant with their assignment."""
        server = smtplib.SMTP('smtp.gmail.com')
        for person in self.selection:
            server.connect('smtp.gmail.com', '587')
            server.ehlo()
            server.starttls()
            server.login(sender, password)
            receiver = self.info[person][0]
            secretperson_address = self.info[self.selection[person]][1]
            message = 'Hi Secret Santa {}! \nThe budget this season is: ${} \nYou are gifting: {} \nThis is their address: {}. \nHappy Holidays! 🎁🎄'.format(person, self.budget, self.selection[person],  secretperson_address)
            server.sendmail(sender, receiver, message)
            server.quit()


    def start(self):
        self.neededinfo()
        self.assign()
        self.sendemails()
        
if  __name__ == '__main__':
    hohoho = SecretSanta()
    hohoho.start()
