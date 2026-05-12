import { Component } from '@angular/core';
import { ApiService } from '../../services/api.service';

@Component({
  selector: 'app-upload',
  templateUrl: './upload.component.html',
  styleUrls: ['./upload.component.css']
})
export class UploadComponent {
  selectedFile: File | null = null;
  uploading = false;
  uploadMessage = '';
  uploadSuccess = false;
  uploadError = false;

  constructor(private apiService: ApiService) { }

  onFileSelected(event: any): void {
    const file: File = event.target.files[0];
    if (file && file.type === 'application/pdf') {
      this.selectedFile = file;
      this.uploadError = false;
      this.uploadMessage = '';
    } else {
      this.uploadError = true;
      this.uploadMessage = 'Please select a valid PDF file';
      this.selectedFile = null;
    }
  }

  clearSelection(): void {
    this.selectedFile = null;
    this.uploadError = false;
    this.uploadMessage = '';
  }

  uploadPdf(): void {
    if (!this.selectedFile) {
      this.uploadError = true;
      this.uploadMessage = 'Please select a PDF file first';
      return;
    }

    this.uploading = true;
    this.uploadError = false;
    this.uploadSuccess = false;
    this.uploadMessage = 'Uploading...';

    this.apiService.uploadPdf(this.selectedFile).subscribe({
      next: (response) => {
        this.uploading = false;
        this.uploadSuccess = true;
        this.uploadMessage = `File uploaded successfully! Created ${response.chunks} chunks.`;
        this.selectedFile = null;
      },
      error: (error) => {
        this.uploading = false;
        this.uploadError = true;
        this.uploadMessage = `Upload failed: ${error.error?.detail || error.message || 'Unknown error'}`;
      }
    });
  }
}
