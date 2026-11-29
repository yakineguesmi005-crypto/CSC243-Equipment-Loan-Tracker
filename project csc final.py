import json

class Equipment:
    def __init__(self, Id, equipment_type, status='available'):
        self.Id=Id
        self.equipment_type=equipment_type
        self.status=status

    def to_dict(self):
        return {'Id': self.Id,'equipment_type': self.equipment_type,'status': self.status}


class loan_tracker:
    def __init__(self):
        self.equipment={}
        self.loans=[]

    def add_equipments(self):
        Id=input().strip()
        equipment_type=input().strip()

        if not Id or not equipment_type:
            print('error')
            return

        if Id in self.equipment:
            print('error')
            return
        item=Equipment(Id, equipment_type)
        self.equipment[Id]=item
        print("equipment added successfully")
        
    def search_equipment(self):
        print("Search methods")
        print('1 for ID')
        print('2 for type')
        try:
            method_chosen=int(input())
        except ValueError:
            print('invalid input')
            return
        if method_chosen==1:
            Id = input().strip()
            if Id in self.equipment:
                print(self.equipment[Id].to_dict())
            else:
                print('equipment not found')
        elif method_chosen==2:
            equipment_type=input()
            found=False
            for item in self.equipment.values():
                if item.equipment_type.lower()==equipment_type.lower():
                    print(item.to_dict())
                    found=True
            if not found:
                print('equipment not found')
        else:
            print('invalid input')
    def day(self, notification):
        while True:
            try:
                day=int(input(notification))
                if day < 0:
                    print('error')
                else:
                    return day
            except ValueError:
                print('error')
                
    def borrow_equipment(self):
        Id=input().strip()
        borrower=input().strip()
        if not borrower.strip():
            print('error')
            return
        if Id not in self.equipment:
            print('equipment not found')
            return
        item=self.equipment[Id]
        if item.status != 'available':
            print('equipment not available')
            return
        count = 0
        for loan in self.loans:
            if loan['borrower']==borrower and loan['in process']:
                count +=1
        if count >=3:
            print('maximum of 3 equipment can be borrowed')
            return
        day_of_checkout=self.day("Enter checkout day: ")
        due_day=self.day("Enter due day: ")
        if due_day < day_of_checkout:
            print('error')
            return
        loan={'Id': Id,'borrower': borrower,'day of checkout': day_of_checkout,'due day': due_day,'in process': True}
        self.loans.append(loan)
        item.status='loaned'
        print('item borrowed')
        
    def return_equipment(self):
        Id=input('equipment id: ').strip()
        open_loan=None
        for loan in self.loans:
            if loan['Id']==Id and loan['in process']:
                open_loan=loan
                break
        if open_loan is None:
            print('no open loan for this equipment')
            return None
        return_day=self.day('return day:')
        if return_day<open_loan['day of checkout']:
            print('error')
            return None
        
        damaged=''
        while damaged not in ('y','n'):
            damaged=input('is it damaged y or n? ').strip().lower()
        open_loan['in process']=False
        late=return_day-open_loan['due day']
        if late<0:
            late=0
        item=self.equipment[Id]
        if damaged=='y':
            item.status='maintenance'
        else:
            item.status='available'
        print('item returned, late days:',late)
        return late   
        
        
   
    def overdue_report(self):
        today=self.day('today:')
        result={}
        for loan in self.loans:
            if loan['in process'] and today>loan['due day']:
                late=today-loan['due day']
                who=loan['borrower']
                if who in result:
                    result[who]+=late
                else:
                    result[who]=late
        if len(result)==0:
            print('no overdue loans')
        else:
            for who in result:
                print(who,'total late days:',result[who])
        return result


    def counts(self):
        counts={'available':0,'loaned':0,'maintenance':0}
        for item in self.equipment.values():
            counts[item.status]+=1
        print(counts)
        return counts
     
    def save(self):
            filename=input().strip()
            if not filename:
                filename='loan_data.json'
            elif not filename.lower().endswith('.json'):
                filename +='.json'
    
            totals={'available': 0, 'loaned': 0, 'maintenance': 0}
            for item in self.equipment.values():
                totals[item.status] +=1
    
            data = {
                'equipment': [item.to_dict() for item in self.equipment.values()],'loans': self.loans,'status_counts': totals}
    
            try:
                with open(filename, 'w') as file:
                    json.dump(data, file, indent=4)
                print('data saved to', filename)
            except OSError:
                print('error: could not save the file') 
                
    def load(self):
        filename=input().strip()
        if not filename:
            filename='loan_data.json'
        elif not filename.lower().endswith('.json'):
            filename+='.json'
        try:
            file=open(filename,'r')
            data=json.load(file)
            file.close()
            self.equipment={}
            for item in data['equipment']:
                equipment=Equipment(item['Id'],item['equipment_type'],item['status'])
                self.equipment[item['Id']]=equipment
            self.loans=data['loans']
            print('data loaded successfully')
        except FileNotFoundError:
            print('error: file not found')
        except (json.JSONDecodeError, KeyError, TypeError):
            print('error: invalid file')
        except OSError:
            print('error: could not load the file')
            
            
            
    def menu (self):
        while True:
            print ('1 add equipment')
            print('2 search equipment')
            print('3 borrow equipment ')
            print('4 return equipment')
            print ('5 overdue')
            print('6 count')
            print ('7 save')
            print('8 load')
            print('9 exit')
        
           
            choice = (input()).strip()
            if choice=='1':
               self.add_equipments()
            elif choice=='2':
               self.search_equipment()
            elif choice=='3':
               self.borrow_equipment()
            elif choice=='4':
               self.return_equipment()
            elif choice=='5' :
               self.overdue_report()
            elif choice=='6':
               self.counts()
            elif choice=='7':
               self.save()
            elif choice=='8':
                self.load()
            elif choice=='9':
               break
            else:print ('invalid input') 
if __name__=='__main__':  
    tracker = loan_tracker()
    tracker.menu()