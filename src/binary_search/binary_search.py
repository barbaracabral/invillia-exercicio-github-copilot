class BinarySearch:
    def __init__(self, arr):
        # Garante que o array está ordenado na inicialização
        self.arr = sorted(arr)
    
    def search(self, target):
        """
        Realiza a busca binária por um elemento no array
        
        Args:
            target: Valor a ser procurado
            
        Returns:
            int: Índice do elemento se encontrado, -1 caso contrário
        """
        left, right = 0, len(self.arr) - 1
        
        while left <= right:
            mid = (left + right) // 2
            if self.arr[mid] == target:
                return mid
            elif self.arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1
    
    def get_sorted_array(self):
        """Retorna o array ordenado"""
        return self.arr