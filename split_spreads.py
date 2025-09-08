import fitz  # Import PyMuPDF library

def split_and_merge_pdf_horizontally(input_pdf_path, output_pdf_path):
    """
    Splits each page of a PDF file into left and right halves and
    merges them into a new PDF. Each page becomes two pages.

    Args:
        input_pdf_path (str): The path to the input PDF file.
        output_pdf_path (str): The path to the output PDF file.
    """
    try:
        # Open the input PDF file
        input_doc = fitz.open(input_pdf_path)
        # Create a new, empty PDF file to store the results
        output_doc = fitz.open()

        # Process each page of the input document
        for page_num in range(input_doc.page_count):
            page = input_doc.load_page(page_num)
            page_rect = page.rect  # Get the original page dimensions

            # Define the region for the left half
            left_half_rect = fitz.Rect(
                page_rect.x0,
                page_rect.y0,
                page_rect.x1 / 2,
                page_rect.y1
            )

            # Define the region for the right half
            right_half_rect = fitz.Rect(
                page_rect.x1 / 2,
                page_rect.y0,
                page_rect.x1,
                page_rect.y1
            )

            # Insert the left half page into the new document
            # Create a new page with half the original width
            output_doc.insert_page(
                -1,
                width=page_rect.width / 2,
                height=page_rect.height
            )
            new_page_left = output_doc[-1]
            # Draw the content of the original page's left half onto the new page
            new_page_left.show_pdf_page(new_page_left.rect, input_doc, page_num, clip=left_half_rect)

            # Insert the right half page into the new document
            # Create a second new page with half the original width
            output_doc.insert_page(
                -1,
                width=page_rect.width / 2,
                height=page_rect.height
            )
            new_page_right = output_doc[-1]
            # Draw the content of the original page's right half onto the second new page
            new_page_right.show_pdf_page(new_page_right.rect, input_doc, page_num, clip=right_half_rect)

        # Save the new PDF file
        output_doc.save(output_pdf_path)
        output_doc.close()
        input_doc.close()
        print(f"Successfully processed '{input_pdf_path}' and saved to '{output_pdf_path}'.")

    except Exception as e:
        print(f"An error occurred while processing the PDF: {e}")

if __name__ == "__main__":
    # Example usage, please replace the paths below with your actual file paths
    input_file = "/Users/alichen/Desktop/pdfflipper/input.pdf"
    output_file = "/Users/alichen/Desktop/pdfflipper/output.pdf"

    # Execute the function
    split_and_merge_pdf_horizontally(input_file, output_file)