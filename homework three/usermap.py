import random
import string

class PasswordError(Exception):
    """Custom error to be used in UserMap when wrong password is given for a user."""
    def __init__(self, message):
        self.message = message
    def __repr__(self):
        return f"PasswordError: {repr(self.message)}"

class UserRecord:
    def __init__(self, username, password):
        self.username = username  
        self.salt = "".join(random.choices(string.ascii_letters+string.digits, k=8))
        self.password_hash = hash(password+self.salt)
        
    def __repr__(self):
        """Returns a string represention of a UserRecord."""
        return f"UserRecord: {self.username}"

class UserMap:
    def __init__(self):
        self._num_buckets = 8
        self._max_load_factor = .75
        self._len = 0
        self._buckets = [None for i in range(self._num_buckets)]

    def __len__(self):  
        """Returns the number of records stored in the database"""
        return self._len

    def __getitem__(self, username):
        """Returns the stored user record for a given username"""
        index = hash(username) % self._num_buckets
        original_index = index

        while self._buckets[index] is not None:
            if self._buckets[index].username == username:
                return self._buckets[index]
            index = (index + 1) % self._num_buckets
            if index == original_index:
                break
        
        raise KeyError(f"Username {username} not found in databese")
    
    def __contains__(self, username):
        """Returns True if a given username is in the database,
        False otherwise"""
        try:
            self[username]
            return True
        except KeyError:
            return False
            
    def add_user(self, username, password):
        """Adds new user while verifies if input already exists"""
        if username in self:
            raise RuntimeError(f"Username {username} is already registered")
        
        if (self._len +1) / self._num_buckets > self._max_load_factor:
            self._double()
        
        new_record = UserRecord(username, password)
        index = hash(username) % self._num_buckets
        while self._buckets[index] is not None:
            index = (index + 1) % self._num_buckets

        self._buckets[index] = new_record
        self._len += 1

    def update_password(self, username, current_password, new_password):
        """Updates the user's password if and only if the supplied 
        current_password is correct"""
        record = self[username]

        current_hash = hash(current_password + record.salt)
        if current_hash != record.password_hash:
            raise PasswordError("Wrong password")
        
        record.salt = "".join(random.choices(string.ascii_letters+string.digits, k=8))
        record.password_hash = hash(new_password+record.salt)
    
    def _double(self):
        old_buckets = self._buckets

        self._num_buckets *= 2
        self._buckets = [None for i in range(self._num_buckets)]
        self._len = 0

        for bucket in old_buckets:
            if bucket is not None:
                index = hash(bucket.username) % self._num_buckets
                while self._buckets[index] is not None:
                    index = (index +1) % self._num_buckets

                self._buckets[index] = bucket
                self._len += 1

    def __repr__(self):
        """Returns a string representation of the internal storage of UserMap."""
        return "\n".join(f"bucket{b}: {rec}" for b, rec in enumerate(self._buckets) if rec is not None)

