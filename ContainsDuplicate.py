class containsDuplicate:
    def containsDuplicate(self, nums):
        store = set()
        for num in nums:
            if num in store:
                return True
            store.add(num)
        return False



containsDuplicate = containsDuplicate()
print(containsDuplicate.containsDuplicate([7, 1, 5, 3, 6, 0]))
