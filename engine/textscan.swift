// Prints, for each picture given on stdin, how much of it is covered by writing (0-1) and what it says.
import Vision; import Foundation
while let p = readLine() {
  autoreleasepool {
    let r = VNRecognizeTextRequest(); r.recognitionLevel = .accurate; r.recognitionLanguages = ["ja-JP", "en-US"]; r.usesLanguageCorrection = false; r.minimumTextHeight = 0.02
    try? VNImageRequestHandler(url: URL(fileURLWithPath: p)).perform([r])
    let o = (r.results ?? []).filter { ($0.topCandidates(1).first?.confidence ?? 0) >= 0.3 }
    let a = o.reduce(0.0) { $0 + Double($1.boundingBox.width * $1.boundingBox.height) }
    print("\(p)\t\(String(format: "%.4f", a))\t" + o.compactMap { $0.topCandidates(1).first?.string }.joined(separator: " / ").replacingOccurrences(of: "\t", with: " "))
  }
}
