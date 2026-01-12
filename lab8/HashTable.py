from ListMapping import ListMapping

class HashTable:
    def __init__(self):
        self._htsize = 5      # initial size of hash table
        self._buckets = [None] * self._htsize  # renamed
        self._n = 0           # number of items added in map

    def put(self, key, value):
        """ put the key-value pair in the right bucket. """
        #Evaluate the address of bucket to hold key-value pair
        if self._n == self._htsize:
            self._double()

        index = hash(key) % self._htsize  
        bucket = self._buckets[index]

        if bucket is None:
            bucket = ListMapping()
            self._buckets[index] = bucket
        try:
            bucket.get(key)
        except KeyError:
            self._n += 1

        bucket.put(key, value)

    def get(self, key):
        """ Returns the value associated with key from the right bucket. """
        index = hash(key) % self._htsize
        bucket = self._buckets[index]

        if bucket is None:
            raise KeyError("Key not found")
        return bucket.get(key)

    def _get_bucket(self, key):
        """ Returns the right jth bucket depending on key. """
        #calculate jth index with the help of hash function as discussed in class
        jth_index = hash(key) % self._htsize
        return self._buckets[jth_index]
        
    def remove(self, key):
        """ Remove the object associated with key. """
        #After removing, decrease the size of entries in map
        bucket = self._get_bucket(key)
        if bucket is not None:
            bucket.remove(key)
            self._n -= 1
        else:
            raise KeyError("Key not found")

    def _double(self):
        """ Doubles the size of hash table. """
        #Create a new hash table with size double the original one
        #After creating a new double-sized hash table, add the contents
        #of original hash table in it.
        old_buckets = self._buckets
        self._htsize *= 2
        self._buckets = [None] * self._htsize
        self._n = 0

        for bucket in old_buckets:
            if bucket is not None:
                for key, value in bucket.items():
                    self.put(key, value)

if __name__ == "__main__":
    HM = HashTable()

    HM.put(1, "one")
    HM.put(2, "two")
    HM.put(3, "three")
    HM.put(4, "four")
    HM.put(5, "five")
    HM.put(6, "six")
    HM.put("ten", 10)

    assert(HM.get(2) == "two")
    assert(HM.get(4) == "four")
    assert(HM.get("ten") == 10)
    assert(HM._htsize == 10)
    assert(HM._n == 7)

    print("PASSED")


