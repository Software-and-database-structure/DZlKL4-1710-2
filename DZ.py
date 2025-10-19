import wx
import os

class MainWindow(wx.Frame):
    
    def __init__(self):
        super().__init__(None, title="Картинка", size=(250, 250))
        self.initializeUI()
        
    def initializeUI(self):
        """Настройка приложения."""
        self.SetPosition((300, 300))
        self.setUpMainWindow()
        self.Show() # Отображение окна на экране
       
    def setUpMainWindow(self):
        panel = wx.Panel(self)
        
        # Текстовый элемент
        hello_label = wx.StaticText(panel, label="Здрасьте!", pos=(105, 15))
        
        # Загрузка и отображение изображения
        image = "img1.jpg"
        try:
            if os.path.exists(image):
                # Создаем bitmap из изображения
                bitmap = wx.Bitmap(image, wx.BITMAP_TYPE_ANY)
                
                # Масштабируем изображение
                scaled_bitmap = self.scale_bitmap(bitmap, 200, 150)
                
                # Создаем StaticBitmap для отображения изображения
                world_bitmap = wx.StaticBitmap(panel, bitmap=scaled_bitmap, pos=(25, 40))
            else:
                raise FileNotFoundError(f"Image not found: {image}")
                
        except FileNotFoundError as error:
            print(f"Image not found.\nError: {error}")
            error_label = wx.StaticText(panel, label="Изображение не найдено", pos=(25, 40))
    
    def scale_bitmap(self, bitmap, width, height):
        image = bitmap.ConvertToImage()
        image = image.Scale(width, height, wx.IMAGE_QUALITY_HIGH)
        return wx.Bitmap(image)

if __name__ == '__main__':
    app = wx.App()
    window = MainWindow()
    app.MainLoop()