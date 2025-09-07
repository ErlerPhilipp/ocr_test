def main():
    import matplotlib.pyplot as plt
    from matplotlib.widgets import RectangleSelector
    from transformers import TrOCRProcessor, VisionEncoderDecoderModel
    from PIL import Image
    # import requests
    
    processor = TrOCRProcessor.from_pretrained('fhswf/TrOCR_german_handwritten')
    model = VisionEncoderDecoderModel.from_pretrained('fhswf/TrOCR_german_handwritten')
    print('model loaded')

    def onselect(eclick, erelease):
        x1, y1 = int(eclick.xdata), int(eclick.ydata)
        x2, y2 = int(erelease.xdata), int(erelease.ydata)
        xmin, xmax = sorted([x1, x2])
        ymin, ymax = sorted([y1, y2])
        
        # Crop the selected region from the image
        region = image.crop((xmin, ymin, xmax, ymax))
        
        # Plot the cropped region
        # plt.figure()
        # plt.imshow(region)
        # plt.title('Selected Region')
        # plt.axis('off')
        # plt.show()
        
        # Run OCR on the selected region
        region_pixel_values = processor(images=region, return_tensors='pt').pixel_values
        # print('pixel values shape:', region_pixel_values.shape)
        region_generated_ids = model.generate(region_pixel_values)
        # print('generated ids shape:', region_generated_ids.shape)
        region_generated_text = processor.batch_decode(region_generated_ids, skip_special_tokens=True)[0]
        rect_string = f'[({int(xmin)}, {int(ymin)}), ({int(xmax)}, {int(ymax)})]'
        print(f'Predicted text for {rect_string}: {region_generated_text}')

        # Update the subtitle with the prediction
        ax.set_title(f'Prediction: {region_generated_text}', fontsize=14, color='red', loc='left', pad=12)
        fig.canvas.draw_idle()

        # copy to clipboard (Windows only)
        try:
            import pyperclip
            pyperclip.copy(region_generated_text)
            print('Copied to clipboard.')
        finally:
            pass

    # load image from the IAM database
    # url = 'https://fki.tic.heia-fr.ch/static/img/a01-122-02-00.jpg'
    # image = Image.open(requests.get(url, stream=True).raw).convert("RGB")
    
    # load image from local file system
    # path = r'E:\GoogleDrive\temp\ocr test\20250906_172728.jpg'
    # path = r'E:\GoogleDrive\temp\ocr test\20250907_145744.jpg'
    # path = r'E:\GoogleDrive\temp\ocr test\20250907_145815.jpg'
    path = r'data/ocr_test.jpg'
    image = Image.open(path).convert("RGB")
    print('loaded image size:', image.size)

    # show image
    fig, ax = plt.subplots()
    ax.imshow(image)
    # Optionally, set an initial subtitle
    ax.set_title('Prediction:', fontsize=14, loc='left', pad=12)
    toggle_selector = RectangleSelector(
        ax, onselect,
        useblit=True,
        button=[1],  # left mouse button
        minspanx=5, minspany=5,
        spancoords='pixels',
        interactive=True
    )
    plt.show()

if __name__ == "__main__":
    main()