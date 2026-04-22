import { APIGuide } from "@/components/APIGuide";
import { CostAnalysis } from "@/components/CostAnalysis";
import { Footer } from "@/components/Footer";
import { Gallery } from "@/components/Gallery";
import { Header } from "@/components/Header";
import { Hero } from "@/components/Hero";
import { KeyFeatures } from "@/components/KeyFeatures";
import { References } from "@/components/References";
import { TLDR } from "@/components/TLDR";
import { YouTubeHighlights } from "@/components/YouTubeHighlights";

export default function HomePage() {
  return (
    <>
      <Header />
      <main>
        <Hero />
        <TLDR />
        <KeyFeatures />
        <Gallery />
        <APIGuide />
        <CostAnalysis />
        <YouTubeHighlights />
        <References />
      </main>
      <Footer />
    </>
  );
}
